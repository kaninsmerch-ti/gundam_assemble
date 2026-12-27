import React from 'react';
import {AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {KineticHeader} from '../components/KineticHeader';
import {TacticalBackdrop} from '../components/TacticalBackdrop';

interface Scene5Props {
  p1Frame: number;
  p2Frame: number;
}

const TL_UNITS = [
  {name: 'Torohachi', tl: 1, vp: '5 VP', img: 'images/torohachi.png', color: '#F59E0B', targetX: 16, width: 118},
  {name: 'Delta Plus', tl: 2, vp: '7 VP', img: 'images/delta-plus.png', color: '#38BDF8', targetX: 43, width: 146},
  {name: 'Unicorn', tl: 3, vp: '10 VP', img: 'images/unicorn-color.png', color: '#E11D48', targetX: 73, width: 174},
];

export const Scene5TimelineCaveat: React.FC<Scene5Props> = ({p1Frame, p2Frame}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();

  const pill1 = spring({frame: frame - p1Frame, fps, config: {damping: 18, stiffness: 190}});
  const pill2 = spring({frame: frame - p2Frame, fps, config: {damping: 18, stiffness: 190}});

  return (
    <AbsoluteFill>
      <TacticalBackdrop
        accent="#F59E0B"
        accentSecondary="#E11D48"
        glowX={64}
        glowY={62}
        tagLeft="HONEST CAVEAT // START TIMELINE"
        tagRight="TRADE-OFF"
      />

      <KineticHeader
        topText="แต่แลกด้วยราคา"
        bottomText="10 VP · Start TL 3"
        bottomSize={84}
        bottomColor="#FFFFFF"
        accentColor="#F59E0B"
        barWidth={280}
        startDelay={2}
        topPx={304}
      />

      {/* Staggered caveat pills */}
      <div style={{position: 'absolute', left: 74, top: 530, display: 'flex', gap: 14, flexWrap: 'wrap', width: 796}}>
        <div
          style={{
            padding: '10px 22px',
            borderRadius: 10,
            background: '#E11D48',
            color: '#FFFFFF',
            fontFamily: 'PromptSB, sans-serif',
            fontSize: 28,
            transform: `translate3d(${interpolate(pill1, [0, 1], [-26, 0])}px, 0, 0)`,
            opacity: pill1,
          }}
        >
          แพงที่สุดในกล่อง EX01
        </div>
        <div
          style={{
            padding: '10px 22px',
            borderRadius: 10,
            background: '#1E293B',
            border: '1.5px solid #F59E0B',
            color: '#FDE68A',
            fontFamily: 'PromptSB, sans-serif',
            fontSize: 28,
            transform: `translate3d(${interpolate(pill2, [0, 1], [-26, 0])}px, 0, 0)`,
            opacity: pill2,
          }}
        >
          เริ่มเดินช้ากว่าเพื่อน
        </div>
      </div>

      {/* Distinct Visual #5: Animated Gundam Assemble Timeline Track (TL 1 -> TL 4) */}
      <div
        style={{
          position: 'absolute',
          left: 74,
          top: 660,
          width: 796,
          padding: '32px 28px 36px 28px',
          borderRadius: 26,
          background: 'rgba(11,18,32,0.94)',
          border: '1.5px solid rgba(148,163,184,0.28)',
          boxShadow: '0 26px 56px rgba(0,0,0,0.7)',
        }}
      >
        <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 24}}>
          <span style={{fontFamily: 'KanitEB, sans-serif', fontSize: 30, color: '#FFFFFF'}}>
            TIMELINE ออกตัว (ยิ่งน้อย ยิ่งเดินก่อน!)
          </span>
        </div>

        {/* 4 TL slot header */}
        <div style={{display: 'grid', gridTemplateColumns: 'repeat(4, 1fr)', gap: 12, marginBottom: 26}}>
          {[1, 2, 3, 4].map((n) => (
            <div
              key={n}
              style={{
                textAlign: 'center',
                padding: '10px 0',
                borderRadius: 10,
                background: n === 3 ? 'rgba(225,29,72,0.26)' : 'rgba(255,255,255,0.06)',
                border: `1.5px solid ${n === 3 ? '#E11D48' : 'rgba(255,255,255,0.12)'}`,
                fontFamily: 'KanitEB, sans-serif',
                fontSize: 28,
                color: n === 3 ? '#FDA4AF' : n === 1 ? '#F5B841' : '#CBD5E1',
              }}
            >
              TL {n}
            </div>
          ))}
        </div>

        {/* Horizontal track lane with miniature cutouts gliding into exact Start TL slot */}
        <div style={{display: 'flex', flexDirection: 'column', gap: 32}}>
          {TL_UNITS.map((u, idx) => {
            const p = spring({frame: frame - 8 - idx * 10, fps, config: {damping: 18, stiffness: 120}});
            const leftPct = interpolate(p, [0, 1], [-2, u.targetX - 8]);
            const isHero = u.tl === 3;
            return (
              <div key={u.name} style={{position: 'relative', height: 152, display: 'flex', alignItems: 'center'}}>
                <div
                  style={{
                    position: 'absolute',
                    left: 0,
                    right: 0,
                    top: '58%',
                    height: 10,
                    borderRadius: 5,
                    background: 'rgba(255,255,255,0.09)',
                  }}
                />
                <div
                  style={{
                    position: 'absolute',
                    left: 0,
                    width: `${leftPct + 12}%`,
                    top: '58%',
                    height: 10,
                    borderRadius: 5,
                    background: u.color,
                    boxShadow: isHero ? '0 0 18px rgba(225,29,72,0.7)' : 'none',
                  }}
                />
                <div
                  style={{
                    position: 'absolute',
                    left: `${leftPct}%`,
                    top: -6,
                    width: u.width,
                    display: 'flex',
                    flexDirection: 'column',
                    alignItems: 'center',
                    transform: 'translate3d(0, 0, 0)',
                  }}
                >
                  <Img
                    src={staticFile(u.img)}
                    style={{
                      width: '100%',
                      height: 'auto',
                      filter: `drop-shadow(0 10px 18px rgba(0,0,0,0.75)) ${isHero ? 'drop-shadow(0 0 16px rgba(225,29,72,0.5))' : ''}`,
                    }}
                  />
                  <div
                    style={{
                      marginTop: 4,
                      padding: '4px 12px',
                      borderRadius: 8,
                      background: u.color,
                      color: isHero || u.tl === 1 ? '#0A0A0A' : '#06121C',
                      fontFamily: 'KanitEB, sans-serif',
                      fontSize: 21,
                      whiteSpace: 'nowrap',
                    }}
                  >
                    {u.name} · TL {u.tl}
                  </div>
                </div>
              </div>
            );
          })}
        </div>

        {/* Summary callout */}
        <div
          style={{
            marginTop: 28,
            paddingTop: 18,
            borderTop: '1px solid rgba(148,163,184,0.2)',
            display: 'flex',
            justifyContent: 'space-between',
            alignItems: 'center',
            fontFamily: 'PromptSB, sans-serif',
            fontSize: 25,
            color: '#E2E8F0',
          }}
        >
          <span>⚡ ท่าแรง Beam Magnum = <span style={{color: '#E11D48', fontFamily: 'KanitEB'}}>TL 4</span></span>
          <span style={{color: '#F5B841', fontFamily: 'KanitB'}}>ต้องวางจังหวะดี</span>
        </div>
      </div>
    </AbsoluteFill>
  );
};
