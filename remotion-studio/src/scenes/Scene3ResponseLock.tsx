import React from 'react';
import {AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {KineticHeader} from '../components/KineticHeader';
import {TacticalBackdrop} from '../components/TacticalBackdrop';

interface Scene3Props {
  badgeFrame: number;
}

const ENEMY_SKILLS = [
  {title: 'Char Kick', tag: 'RESPONSE', desc: 'หลัง Dash ทำ 1 Dmg'},
  {title: 'Guard / Counter', tag: 'RESPONSE', desc: 'สกิลสวนตอนป้องกัน'},
];

export const Scene3ResponseLock: React.FC<Scene3Props> = ({badgeFrame}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();

  const locked = frame >= badgeFrame;
  const slam = spring({frame: frame - badgeFrame, fps, config: {damping: 14, stiffness: 250}});
  const shake =
    locked && frame < badgeFrame + 10
      ? Math.sin((frame - badgeFrame) * 2.4) * interpolate(frame - badgeFrame, [0, 10], [10, 0])
      : 0;
  const zakuIn = spring({frame: frame - 3, fps, config: {damping: 19, stiffness: 165}});
  const sat = interpolate(slam, [0, 1], [1.0, 0.25]);
  const bri = interpolate(slam, [0, 1], [1.0, 0.65]);

  return (
    <AbsoluteFill>
      <TacticalBackdrop
        accent="#E11D48"
        accentSecondary="#38BDF8"
        glowX={52}
        glowY={60}
        tagLeft="ABILITY LOCKDOWN // NT-D"
        tagRight="COUNTERPLAY BLOCKED"
      />

      <KineticHeader
        topText="สกิล Newtype Destroyer"
        bottomText={'ศัตรูกด Response\nไม่ได้เลย'}
        bottomSize={76}
        accentColor="#E11D48"
        barWidth={260}
        startDelay={2}
        topPx={302}
      />

      {/* Distinct Visual #3: Enemy Skill Lockdown UI Panel (Char's Zaku II — NO Unicorn repeat!) */}
      <div
        style={{
          position: 'absolute',
          left: 74,
          top: 618,
          width: 796,
          display: 'flex',
          flexDirection: 'column',
          gap: 18,
          transform: `translate3d(${shake}px, 0, 0)`,
        }}
      >
        <div
          style={{
            position: 'relative',
            padding: '26px 28px',
            borderRadius: 24,
            background: 'rgba(15,23,42,0.92)',
            border: locked ? '2px solid #E11D48' : '2px solid rgba(56,189,248,0.45)',
            boxShadow: locked ? '0 0 42px rgba(225,29,72,0.38)' : '0 20px 44px rgba(0,0,0,0.6)',
            overflow: 'hidden',
          }}
        >
          <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 18}}>
            <span style={{fontFamily: 'KanitEB, sans-serif', fontSize: 30, color: '#FFFFFF'}}>
              ตัวอย่าง: Char&apos;s Zaku II
            </span>
            <span
              style={{
                padding: '5px 14px',
                borderRadius: 8,
                background: locked ? '#E11D48' : 'rgba(56,189,248,0.22)',
                color: '#FFFFFF',
                fontFamily: 'KanitB, sans-serif',
                fontSize: 22,
              }}
            >
              {locked ? 'LOCKED' : 'ACTIVE'}
            </span>
          </div>

          <div style={{display: 'flex', flexDirection: 'column', gap: 14}}>
            {ENEMY_SKILLS.map((sk) => (
              <div
                key={sk.title}
                style={{
                  position: 'relative',
                  padding: '16px 20px',
                  borderRadius: 14,
                  background: locked ? 'rgba(127,29,29,0.25)' : 'rgba(30,41,59,0.9)',
                  border: locked ? '1.5px solid rgba(225,29,72,0.65)' : '1.5px solid rgba(56,189,248,0.38)',
                  display: 'flex',
                  justifyContent: 'space-between',
                  alignItems: 'center',
                }}
              >
                <div>
                  <div style={{fontFamily: 'KanitEB, sans-serif', fontSize: 30, color: locked ? '#94A3B8' : '#FFFFFF'}}>
                    {sk.title}
                  </div>
                  <div style={{fontFamily: 'PromptSB, sans-serif', fontSize: 24, color: locked ? '#64748B' : '#CBD5E1'}}>
                    {sk.desc}
                  </div>
                </div>
                <span
                  style={{
                    padding: '6px 14px',
                    borderRadius: 8,
                    background: locked ? 'rgba(225,29,72,0.28)' : 'rgba(245,184,65,0.22)',
                    border: `1.5px solid ${locked ? '#E11D48' : '#F5B841'}`,
                    color: locked ? '#FDA4AF' : '#F5B841',
                    fontFamily: 'KanitB, sans-serif',
                    fontSize: 21,
                  }}
                >
                  {sk.tag}
                </span>

                {/* Animated crimson strike line across each RESPONSE row */}
                <div
                  style={{
                    position: 'absolute',
                    left: 12,
                    right: 12,
                    top: '50%',
                    height: 6,
                    borderRadius: 3,
                    background: '#E11D48',
                    transformOrigin: '0% 50%',
                    transform: `scaleX(${Math.max(0, slam)})`,
                    boxShadow: '0 0 14px rgba(225,29,72,0.8)',
                    opacity: locked ? 1 : 0,
                  }}
                />
              </div>
            ))}
          </div>

          {/* NT-D Lockdown Stamp */}
          {locked && (
            <div
              style={{
                position: 'absolute',
                left: '50%',
                top: '52%',
                transform: `translate(-50%, -50%) rotate(-6deg) scale(${interpolate(slam, [0, 1], [1.65, 1])})`,
                padding: '12px 30px',
                borderRadius: 12,
                background: '#E11D48',
                color: '#FFFFFF',
                border: '3px solid #FFFFFF',
                fontFamily: 'KanitEB, sans-serif',
                fontSize: 40,
                letterSpacing: '0.05em',
                boxShadow: '0 18px 46px rgba(0,0,0,0.85)',
                whiteSpace: 'nowrap',
              }}
            >
              ✕ RESPONSE LOCKED
            </div>
          )}
        </div>
      </div>

      {/* Bottom Visual Stage: Enemy Char's Zaku II reacting to Lockdown */}
      <div
        style={{
          position: 'absolute',
          left: 190,
          top: 1085,
          width: 680,
          transform: `translate3d(${interpolate(zakuIn, [0, 1], [80, 0])}px, 0, 0) scale(${interpolate(slam, [0, 1], [1.0, 0.94])})`,
          filter: `saturate(${sat}) brightness(${bri}) drop-shadow(0 28px 42px rgba(0,0,0,0.85))`,
        }}
      >
        <Img src={staticFile('images/chars-zaku.png')} style={{width: '100%', height: 'auto'}} />
      </div>
    </AbsoluteFill>
  );
};
