// Zero-dependency Node v26+ Edge Headless CDP deterministic frame renderer
// Renders any HTML5/CSS/SVG/JS page exposing `window.DURATION` and `window.seek(t)`
// with optional multi-subframe 180-degree shutter motion blur via FFmpeg tmix.
//
// Usage:
//   node scripts/render_html_video_cdp.mjs <htmlPath> <outMp4> [--fps 30] [--subframes 2] [--ffmpeg <path>] [--max-frames <n>]

import { spawn } from "node:child_process";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { pathToFileURL } from "node:url";

const BROWSER_CANDIDATES = [
  "C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe",
  "C:\\Program Files\\Microsoft\\Edge\\Application\\msedge.exe",
  "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
  "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe",
];

function parseArgs(argv) {
  const pos = [];
  const opts = {
    fps: 30,
    subframes: 1,
    ffmpeg: "ffmpeg",
    width: 1080,
    height: 1920,
    startFrame: 0,
    endFrame: 0,
    label: "CDP",
  };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === "--fps") opts.fps = Number(argv[++i]);
    else if (a === "--subframes") opts.subframes = Math.max(1, Math.round(Number(argv[++i])));
    else if (a === "--ffmpeg") opts.ffmpeg = argv[++i];
    else if (a === "--width") opts.width = Math.round(Number(argv[++i]));
    else if (a === "--height") opts.height = Math.round(Number(argv[++i]));
    else if (a === "--start-frame") opts.startFrame = Math.max(0, Math.round(Number(argv[++i])));
    else if (a === "--end-frame") opts.endFrame = Math.max(0, Math.round(Number(argv[++i])));
    else if (a === "--max-frames") opts.endFrame = Math.max(0, Math.round(Number(argv[++i])));
    else if (a === "--label") opts.label = argv[++i];
    else pos.push(a);
  }
  if (pos.length < 2) {
    throw new Error("Usage: node render_html_video_cdp.mjs <htmlPath> <outMp4> [--fps 30] [--subframes 1] [--start-frame 0] [--end-frame N] [--ffmpeg <path>]");
  }
  return { htmlPath: path.resolve(pos[0]), outMp4: path.resolve(pos[1]), ...opts };
}

function findBrowser() {
  for (const p of BROWSER_CANDIDATES) {
    if (fs.existsSync(p)) return p;
  }
  throw new Error("Microsoft Edge or Chrome executable not found.");
}

async function waitForDevToolsPort(proc, timeoutMs = 15000) {
  return new Promise((resolve, reject) => {
    let stderrBuf = "";
    const timer = setTimeout(() => {
      reject(new Error(`Timed out waiting for DevTools endpoint. stderr:\n${stderrBuf.slice(-800)}`));
    }, timeoutMs);

    const onData = (chunk) => {
      const s = chunk.toString("utf8");
      stderrBuf += s;
      const m = stderrBuf.match(/DevTools listening on (ws:\/\/[^\s]+)/i);
      if (m) {
        clearTimeout(timer);
        proc.stderr.off("data", onData);
        const u = new URL(m[1]);
        resolve({ wsUrl: m[1], port: u.port, host: u.hostname });
      }
    };
    proc.stderr.on("data", onData);
    proc.once("exit", (code) => {
      clearTimeout(timer);
      reject(new Error(`Browser exited early (code ${code}). stderr:\n${stderrBuf.slice(-800)}`));
    });
  });
}

async function getPageTargetWs(host, port) {
  const url = `http://${host}:${port}/json/list`;
  for (let i = 0; i < 30; i++) {
    try {
      const resp = await fetch(url);
      if (resp.ok) {
        const list = await resp.json();
        const page = list.find((t) => t.type === "page" && t.webSocketDebuggerUrl);
        if (page) return page.webSocketDebuggerUrl;
      }
    } catch {
      // retry
    }
    await new Promise((r) => setTimeout(r, 150));
  }
  throw new Error("Could not find page WebSocket target from /json/list");
}

function createCdpClient(wsUrl) {
  return new Promise((resolve, reject) => {
    const ws = new WebSocket(wsUrl);
    let nextId = 1;
    const pending = new Map();
    const listeners = new Map();

    ws.addEventListener("open", () => {
      const send = (method, params = {}) =>
        new Promise((res, rej) => {
          const id = nextId++;
          pending.set(id, { res, rej, method });
          ws.send(JSON.stringify({ id, method, params }));
        });
      const on = (event, fn) => {
        if (!listeners.has(event)) listeners.set(event, []);
        listeners.get(event).push(fn);
      };
      const waitEvent = (event, timeoutMs = 20000) =>
        new Promise((res, rej) => {
          const timer = setTimeout(() => rej(new Error(`Timeout waiting for CDP event ${event}`)), timeoutMs);
          on(event, function handler(params) {
            clearTimeout(timer);
            const arr = listeners.get(event) || [];
            const idx = arr.indexOf(handler);
            if (idx >= 0) arr.splice(idx, 1);
            res(params);
          });
        });
      resolve({ send, on, waitEvent, close: () => ws.close() });
    });

    ws.addEventListener("message", (ev) => {
      let msg;
      try {
        msg = JSON.parse(typeof ev.data === "string" ? ev.data : ev.data.toString("utf8"));
      } catch {
        return;
      }
      if (msg.id && pending.has(msg.id)) {
        const { res, rej, method } = pending.get(msg.id);
        pending.delete(msg.id);
        if (msg.error) rej(new Error(`CDP ${method} error: ${msg.error.message || JSON.stringify(msg.error)}`));
        else res(msg.result);
      } else if (msg.method && listeners.has(msg.method)) {
        for (const fn of [...listeners.get(msg.method)]) fn(msg.params || {});
      }
    });

    ws.addEventListener("error", (err) => reject(err));
    ws.addEventListener("close", () => {
      for (const [, p] of pending) p.rej(new Error("CDP WebSocket closed"));
      pending.clear();
    });
  });
}

async function main() {
  const opts = parseArgs(process.argv.slice(2));
  const browserPath = findBrowser();
  const tempDir = fs.mkdtempSync(path.join(os.tmpdir(), "ga_cdp_"));
  fs.mkdirSync(path.dirname(opts.outMp4), { recursive: true });

  const browserArgs = [
    "--headless=new",
    "--no-sandbox",
    "--enable-gpu-rasterization",
    "--disable-gpu-vsync",
    "--disable-dev-shm-usage",
    "--hide-scrollbars",
    "--mute-audio",
    "--no-first-run",
    "--no-default-browser-check",
    "--allow-file-access-from-files",
    "--remote-debugging-port=0",
    `--user-data-dir=${tempDir}`,
    `--window-size=${opts.width},${opts.height}`,
    "about:blank",
  ];

  let browser = null;
  let cdp = null;
  let ff = null;

  try {
    browser = spawn(browserPath, browserArgs, { stdio: ["ignore", "ignore", "pipe"] });
    const { host, port } = await waitForDevToolsPort(browser);
    const pageWs = await getPageTargetWs(host, port);
    cdp = await createCdpClient(pageWs);

    await cdp.send("Page.enable");
    await cdp.send("Runtime.enable");
    await cdp.send("Emulation.setDeviceMetricsOverride", {
      width: opts.width,
      height: opts.height,
      deviceScaleFactor: 1,
      mobile: false,
    });

    const fileUrl = pathToFileURL(opts.htmlPath).href;
    const loadPromise = cdp.waitEvent("Page.loadEventFired", 30000);
    await cdp.send("Page.navigate", { url: fileUrl });
    await loadPromise;

    const readyRes = await cdp.send("Runtime.evaluate", {
      expression: `(async () => {
        await document.fonts.ready;
        const imgs = [...document.images];
        await Promise.all(imgs.map(i => i.complete ? i.decode().catch(() => {}) : new Promise(r => { i.onload = () => i.decode().catch(() => {}).finally(r); i.onerror = r; })));
        return { duration: Number(window.DURATION || 0), ready: typeof window.seek === 'function', fonts: document.fonts.size, imgs: imgs.length };
      })()`,
      awaitPromise: true,
      returnByValue: true,
    });
    const meta = readyRes.result?.value;
    if (!meta || !meta.ready || meta.duration <= 0) {
      throw new Error(`Page not ready for deterministic rendering: ${JSON.stringify(meta)}`);
    }

    const totalAll = Math.ceil(meta.duration * opts.fps);
    const startFrame = Math.min(opts.startFrame, totalAll);
    const endFrame = opts.endFrame > 0 ? Math.min(opts.endFrame, totalAll) : totalAll;
    const shardFrames = Math.max(0, endFrame - startFrame);
    const K = opts.subframes;
    const inFps = opts.fps * K;
    const shutterDt = 1 / (opts.fps * 2 * K);

    console.log(`[${opts.label}] Ready: duration=${meta.duration.toFixed(3)}s | frames=[${startFrame}..${endFrame}) (${shardFrames}) | ${opts.width}x${opts.height} @ ${opts.fps}fps | subframes=${K}`);

    const ffArgs = [
      "-loglevel", "error", "-y",
      "-f", "image2pipe",
      "-framerate", String(inFps),
      "-c:v", "mjpeg",
      "-i", "-",
    ];
    if (K > 1) {
      const weights = Array(K).fill("1").join(" ");
      ffArgs.push(
        "-vf",
        `tmix=frames=${K}:weights='${weights}',select='eq(mod(n\\,${K})\\,${K - 1})',setpts=N/${opts.fps}/TB,format=yuv420p`
      );
    } else {
      ffArgs.push("-vf", "format=yuv420p");
    }
    ffArgs.push(
      "-r", String(opts.fps),
      "-c:v", "libx264",
      "-preset", "fast",
      "-crf", "17",
      "-g", "30",
      "-keyint_min", "30",
      "-sc_threshold", "0",
      "-pix_fmt", "yuv420p",
      "-movflags", "+faststart",
      opts.outMp4
    );

    ff = spawn(opts.ffmpeg, ffArgs, { stdio: ["pipe", "ignore", "pipe"] });
    let ffErr = "";
    ff.stderr.on("data", (d) => { ffErr += d.toString("utf8"); });
    let ffCode = null;
    const ffClosed = new Promise((r) => ff.on("close", (c) => { ffCode = c; r(c); }));
    ff.stdin.on("error", () => {});

    const tStart = Date.now();
    for (let f = startFrame; f < endFrame && ffCode === null; f++) {
      for (let k = 0; k < K && ffCode === null; k++) {
        const subOffset = K === 1 ? 0 : (k - (K - 1) / 2) * shutterDt * 2;
        const t = Math.max(0, Math.min(meta.duration, f / opts.fps + subOffset));
        await cdp.send("Runtime.evaluate", {
          expression: `window.seek(${t.toFixed(6)}); true;`,
          returnByValue: true,
        });
        const shot = await cdp.send("Page.captureScreenshot", {
          format: "jpeg",
          quality: 96,
          optimizeForSpeed: true,
        });
        const buf = Buffer.from(shot.data, "base64");
        if (!ff.stdin.write(buf)) {
          await Promise.race([new Promise((r) => ff.stdin.once("drain", r)), ffClosed]);
        }
      }
      const done = f - startFrame + 1;
      if (done === 1 || done % 40 === 0 || f === endFrame - 1) {
        const elapsed = ((Date.now() - tStart) / 1000).toFixed(1);
        const rate = (done / Math.max(0.01, (Date.now() - tStart) / 1000)).toFixed(2);
        console.log(`[${opts.label}] ${done}/${shardFrames} (${elapsed}s, ${rate} fps)`);
      }
    }

    ff.stdin.end();
    await ffClosed;
    if (ffCode !== 0) {
      throw new Error(`FFmpeg failed (exit ${ffCode}):\n${ffErr}`);
    }
    const stat = fs.statSync(opts.outMp4);
    console.log(`[${opts.label}] DONE: ${path.basename(opts.outMp4)} (${stat.size.toLocaleString()} bytes)`);
  } finally {
    try { cdp?.close(); } catch {}
    try { browser?.kill("SIGKILL"); } catch {}
    // Tiny wait before removing temp user-data-dir on Windows
    await new Promise((r) => setTimeout(r, 300));
    try { fs.rmSync(tempDir, { recursive: true, force: true }); } catch {}
  }
}

main().catch((err) => {
  console.error("[CDP ERROR]", err);
  process.exit(1);
});
