import {continueRender, delayRender, staticFile} from 'remotion';

let loaded = false;

export const loadThaiFonts = () => {
  if (loaded) return;
  loaded = true;
  const handle = delayRender('Loading local Thai fonts');
  const defs = [
    new FontFace('KanitEB', `url(${staticFile('fonts/Kanit-ExtraBold.ttf')})`, {weight: '800', style: 'normal'}),
    new FontFace('KanitB', `url(${staticFile('fonts/Kanit-Bold.ttf')})`, {weight: '700', style: 'normal'}),
    new FontFace('PromptSB', `url(${staticFile('fonts/Prompt-SemiBold.ttf')})`, {weight: '600', style: 'normal'}),
  ];
  Promise.all(defs.map((f) => f.load().then((lf) => document.fonts.add(lf))))
    .then(() => continueRender(handle))
    .catch((err) => {
      console.error('Font load error:', err);
      continueRender(handle);
    });
};
