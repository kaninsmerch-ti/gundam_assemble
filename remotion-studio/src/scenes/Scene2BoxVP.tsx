import React from 'react';
import {AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {KineticHeader} from '../components/KineticHeader';
import {TacticalBackdrop} from '../components/TacticalBackdrop';

const VP_BARS = [
  {name: 'Torohachi', sub: 'EX01-U02', vp: 5, color: '#F59E0B', pct: 50},
  {name: 'Delta Plus', sub: 'EX01-U03', vp: 7, color: '#38BDF8', pct: 70},
  {name: 'Unicorn Gundam', sub: 'EX01-U01', vp: 10, color: '#E11D48', pct: 100},
];

export const Scene2BoxVP: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();

  const boxIn = spring({frame: frame - 3, fps, config: {damping: 18, stiffness: 150}});
  const boxTilt = interpolate(boxIn, [0, 1], [-16, -4]);
  const boxY = interpolate(boxIn, [0, 1], [80, 0]);
  const pillIn = spring({frame: frame - 10, fps, config: {damping: 18, stiffness: 190}});

  return (
    <AbsoluteFill>
      <TacticalBackdrop
        accent="#F5B841"
        accentSecondary="#E11D48"
        glowX={46}
        glowY={52}
        tagLeft="EXPANSION PACK 01 // BOX ROSTER"
        tagRight="22 VP SQUAD"
      />

      <KineticHeader
        topText="แต่มันคือตัว 10 VP ที่"
        bottomText="ปิดสกิลสวน"
        bottomColor="#F5B841"
        bottomSize={94}
        accentColor="#E11D48"
        barWidth={280}
        startDelay={2}
        topPx={302}
      />

      {/* Ability tag */}
      <div
        style={{
          position: 'absolute',
          left: 74,
          top: 526,
          padding: '8px 20px',
          borderRadius: 10,
          background: '#E11D48',
          color: '#FFFFFF',
          fontFamily: 'KanitB, sans-serif',
          fontSize: 27,
          letterSpacing: '0.04em',
          boxShadow: '0 10px 28px rgba(225,29,72,0.45)',
          transform: `translate3d(${interpolate(pillIn, [0, 1], [-30, 0])}px, 0, 0)`,
          opacity: pillIn,
        }}
      >
        NEWTYPE DESTROYER · ONGOING
      </div>

      {/* Distinct Visual #2A: Official EX01 Box Cover in sleek 3D card */}
      <div
        style={{
          position: 'absolute',
          left: 74,
          top: 635,
          width: 796,
          perspective: 1100,
        }}
      >
        <div
          style={{
            borderRadius: 24,
            overflow: 'hidden',
            border: '2px solid rgba(245,184,65,0.52)',
            boxShadow: '0 28px 60px rgba(0,0,0,0.75), 0 0 40px rgba(225,29,72,0.22)',
            transform: `translate3d(0, ${boxY}px, 0) rotateY(${boxTilt}deg) rotateX(4deg)`,
            background: '#0F172A',
          }}
        >
          <Img src={staticFile('images/ex01-box-cover.png')} style={{width: '100%', height: 'auto', display: 'block'}} />
        </div>
      </div>

      {/* Distinct Visual #2B: Staggered VP Cost Comparison Bars */}
      <div
        style={{
          position: 'absolute',
          left: 74,
          top: 1190,
          width: 796,
          padding: '26px 28px',
          borderRadius: 22,
          background: 'rgba(12,18,32,0.9)',
          border: '1.5px solid rgba(148,163,184,0.25)',
          boxShadow: '0 20px 48px rgba(0,0,0,0.65)',
          display: 'flex',
          flexDirection: 'column',
          gap: 18,
        }}
      >
        <div style={{fontFamily: 'KanitB, sans-serif', fontSize: 24, color: '#94A3B8', letterSpacing: '0.08em'}}>
          เทียบค่า VP ในกล่อง EX01
        </div>
        {VP_BARS.map((b, i) => {
          const barProg = spring({frame: frame - 14 - i * 6, fps, config: {damping: 20, stiffness: 150}});
          const isHero = b.vp === 10;
          return (
            <div key={b.name} style={{display: 'flex', flexDirection: 'column', gap: 7}}>
              <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'baseline'}}>
                <span style={{fontFamily: isHero ? 'KanitEB, sans-serif' : 'PromptSB, sans-serif', fontSize: 28, color: isHero ? '#FFFFFF' : '#CBD5E1'}}>
                  {b.name} <span style={{fontSize: 22, color: '#64748B'}}>· {b.sub}</span>
                </span>
                <span style={{fontFamily: 'KanitEB, sans-serif', fontSize: 32, color: isHero ? '#F5B841' : b.color}}>
                  {b.vp} VP
                </span>
              </div>
              <div style={{width: '100%', height: 22, borderRadius: 11, background: 'rgba(255,255,255,0.08)', overflow: 'hidden'}}>
                <div
                  style={{
                    width: `${b.pct * barProg}%`,
                    height: '100%',
                    borderRadius: 11,
                    background: isHero ? 'linear-gradient(90deg, #E11D48 0%, #F5B841 100%)' : b.color,
                    boxShadow: isHero ? '0 0 20px rgba(225,29,72,0.55)' : 'none',
                  }}
                />
              </div>
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
};
