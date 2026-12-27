import React from 'react';
import {AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {KineticHeader} from '../components/KineticHeader';
import {TacticalBackdrop} from '../components/TacticalBackdrop';

interface Scene4Props {
  specFrame: number;
}

const hexPoints = (cx: number, cy: number, r: number): string => {
  return Array.from({length: 6}, (_, i) => {
    const a = (Math.PI / 180) * (60 * i - 30);
    return `${(cx + r * Math.cos(a)).toFixed(1)},${(cy + r * Math.sin(a)).toFixed(1)}`;
  }).join(' ');
};

export const Scene4BeamMagnum: React.FC<Scene4Props> = ({specFrame}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();

  const beamProg = spring({frame: frame - 6, fps, config: {damping: 20, stiffness: 160}});
  const chipIn = spring({frame: frame - specFrame, fps, config: {damping: 18, stiffness: 190}});
  const linkIn = spring({frame: frame - specFrame - 6, fps, config: {damping: 18, stiffness: 170}});

  const hexCenters = [150, 290, 430, 570, 710];

  return (
    <AbsoluteFill>
      <TacticalBackdrop
        accent="#E11D48"
        accentSecondary="#38BDF8"
        glowX={50}
        glowY={56}
        tagLeft="BEAM MAGNUM // TL 4 · RNG 4"
        tagRight="STR 8 DICE"
      />

      <KineticHeader
        topText="Beam Magnum · 4 ช่อง · 8 เต๋า"
        bottomText="คริแรง + บัฟเพื่อน"
        bottomSize={82}
        accentColor="#E11D48"
        barWidth={340}
        startDelay={2}
        topPx={302}
      />

      {/* Spec Chips */}
      <div
        style={{
          position: 'absolute',
          left: 74,
          top: 522,
          display: 'flex',
          gap: 12,
          flexWrap: 'wrap',
          width: 796,
          opacity: chipIn,
          transform: `translate3d(0, ${interpolate(chipIn, [0, 1], [22, 0])}px, 0)`,
        }}
      >
        <div
          style={{
            padding: '9px 18px',
            borderRadius: 10,
            background: 'rgba(15,23,42,0.92)',
            border: '1.5px solid #F5B841',
            fontFamily: 'PromptSB, sans-serif',
            fontSize: 26,
            color: '#FFFFFF',
          }}
        >
          TL 4 · คริ <span style={{color: '#F5B841'}}>+1 ดาเมจ/Upgrade</span>
        </div>
        <div
          style={{
            padding: '9px 18px',
            borderRadius: 10,
            background: 'rgba(56,189,248,0.18)',
            border: '1.5px solid #38BDF8',
            fontFamily: 'PromptSB, sans-serif',
            fontSize: 26,
            color: '#FFFFFF',
          }}
        >
          บัฟเพื่อน Rng 3
        </div>
      </div>

      {/* Distinct Visual #4A: Glowing 4-Hex Range Firing Lane */}
      <div style={{position: 'absolute', left: 50, top: 615, width: 920, height: 260}}>
        <svg width={920} height={260}>
          {hexCenters.map((cx, i) => {
            const lit = frame >= 6 + i * 4;
            const isAttacker = i === 0;
            const isTarget = i === 4;
            return (
              <polygon
                key={`hex-${cx}`}
                points={hexPoints(cx, 125, 56)}
                fill={isAttacker ? 'rgba(130,18,44,0.88)' : isTarget ? 'rgba(105,74,10,0.88)' : lit ? 'rgba(26,18,36,0.86)' : 'rgba(15,23,42,0.85)'}
                stroke={isTarget ? '#F5B841' : lit ? '#E11D48' : 'rgba(148,163,184,0.35)'}
                strokeWidth={isAttacker || isTarget ? 3.5 : 2}
              />
            );
          })}
          {/* Subtle laser glow behind labels, never crossing through text */}
          <line
            x1={150}
            y1={125}
            x2={150 + 560 * beamProg}
            y2={125}
            stroke="#E11D48"
            strokeWidth={14}
            strokeLinecap="round"
            opacity={0.32}
          />
          {hexCenters.map((cx, i) => {
            const isAttacker = i === 0;
            const isTarget = i === 4;
            return (
              <text
                key={`lbl-${cx}`}
                x={cx}
                y={134}
                textAnchor="middle"
                fill={isTarget ? '#FDE68A' : '#FFFFFF'}
                fontFamily="KanitEB, sans-serif"
                fontSize={24}
              >
                {isAttacker ? 'RX-0' : isTarget ? 'RNG 4' : `${i}`}
              </text>
            );
          })}
        </svg>
      </div>

      {/* Distinct Visual #4B: 8x Animated Black/Gold D10 Dice Cascade */}
      <div
        style={{
          position: 'absolute',
          left: 74,
          top: 882,
          width: 796,
          padding: '24px 26px',
          borderRadius: 22,
          background: 'rgba(12,18,32,0.9)',
          border: '1.5px solid rgba(225,29,72,0.4)',
        }}
      >
        <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 16}}>
          <span style={{fontFamily: 'KanitEB, sans-serif', fontSize: 28, color: '#FFFFFF'}}>
            ลูกเต๋า D10 โจมตี (Str 8)
          </span>
          <span style={{fontFamily: 'KanitB, sans-serif', fontSize: 24, color: '#F5B841'}}>
            CRIT: 9–10 (+1/UPG)
          </span>
        </div>
        <div style={{display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: 16}}>
          {[7, 9, 3, 10, 6, 2, 4, 9].map((val, idx) => {
            const dPop = spring({frame: frame - 10 - idx * 3, fps, config: {damping: 14, stiffness: 230}});
            const isCrit = val >= 9;
            const isMiss = val <= 3;
            return (
              <div
                key={idx}
                style={{
                  height: 92,
                  borderRadius: 16,
                  background: isCrit
                    ? 'linear-gradient(145deg, #2B1F06 0%, #523908 100%)'
                    : isMiss
                      ? 'linear-gradient(145deg, #0F131A 0%, #1A202C 100%)'
                      : 'linear-gradient(145deg, #111827 0%, #1E293B 100%)',
                  border: `2.5px solid ${isCrit ? '#F5B841' : isMiss ? '#475569' : '#38BDF8'}`,
                  boxShadow: isCrit ? '0 0 22px rgba(245,184,65,0.4)' : '0 8px 18px rgba(0,0,0,0.5)',
                  display: 'flex',
                  flexDirection: 'column',
                  alignItems: 'center',
                  justifyContent: 'center',
                  opacity: dPop * (isMiss ? 0.72 : 1),
                  transform: `scale(${interpolate(dPop, [0, 1], [0.4, 1])})`,
                }}
              >
                <span style={{fontFamily: 'KanitEB, sans-serif', fontSize: 38, color: isCrit ? '#F5B841' : isMiss ? '#94A3B8' : '#FFFFFF', lineHeight: 1}}>
                  {val}
                </span>
                <span style={{fontFamily: 'KanitB, sans-serif', fontSize: 15, color: isCrit ? '#FDE68A' : isMiss ? '#64748B' : '#7DD3FC', marginTop: 3}}>
                  {isCrit ? 'CRIT!' : isMiss ? 'MISS' : 'HIT'}
                </span>
              </div>
            );
          })}
        </div>
      </div>

      {/* Distinct Visual #4C: Psycho-Frame Synchrony Ally Buff Link (Delta Plus) */}
      <div
        style={{
          position: 'absolute',
          left: 74,
          top: 1236,
          width: 796,
          padding: '20px 26px',
          borderRadius: 22,
          background: 'rgba(14,116,144,0.18)',
          border: '1.5px solid rgba(56,189,248,0.65)',
          display: 'flex',
          alignItems: 'center',
          gap: 24,
          opacity: linkIn,
          transform: `translate3d(0, ${interpolate(linkIn, [0, 1], [36, 0])}px, 0)`,
        }}
      >
        <div style={{width: 190, flexShrink: 0}}>
          <Img src={staticFile('images/delta-plus.png')} style={{width: '100%', height: 'auto'}} />
        </div>
        <div>
          <div style={{fontFamily: 'KanitB, sans-serif', fontSize: 22, color: '#38BDF8', letterSpacing: '0.06em'}}>
            PSYCHO-FRAME SYNCHRONY · RNG 3
          </div>
          <div style={{fontFamily: 'KanitEB, sans-serif', fontSize: 36, color: '#FFFFFF', marginTop: 4}}>
            บัฟเพื่อน +1 Str ต่อ Upgrade
          </div>
          <div style={{fontFamily: 'PromptSB, sans-serif', fontSize: 24, color: '#CBD5E1', marginTop: 4}}>
            จ่าย Energy 1 ช่วยทีมยิงแรงขึ้นทั้งวง
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};
