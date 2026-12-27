import React from 'react';
import {AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {TacticalBackdrop} from '../components/TacticalBackdrop';

interface Scene6Props {
  swapFrame: number;
}

export const Scene6SquadClimax: React.FC<Scene6Props> = ({swapFrame}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();

  const uCenter = spring({frame: frame - 3, fps, config: {damping: 16, stiffness: 165}});
  const uLeft = spring({frame: frame - 9, fps, config: {damping: 17, stiffness: 155}});
  const uRight = spring({frame: frame - 12, fps, config: {damping: 17, stiffness: 155}});

  const pAIn = spring({frame: frame - 2, fps, config: {damping: 19, stiffness: 180}});
  const swap = spring({frame: frame - swapFrame, fps, config: {damping: 19, stiffness: 170}});

  const yA = interpolate(pAIn, [0, 1], [110, 0]) + interpolate(swap, [0, 1], [0, -290]);
  const yB = interpolate(swap, [0, 1], [290, 0]);
  const wmX = -frame * 1.9;

  return (
    <AbsoluteFill>
      <TacticalBackdrop
        accent="#E11D48"
        accentSecondary="#F5B841"
        glowX={48}
        glowY={68}
        tagLeft="EX01 // 22 VP LONDO BELL SQUAD"
        tagRight="@TK.TABLETOP"
      />

      {/* Giant subtle scrolling watermark */}
      <div
        style={{
          position: 'absolute',
          left: 0,
          top: 865,
          whiteSpace: 'nowrap',
          fontFamily: 'KanitEB, sans-serif',
          fontSize: 220,
          letterSpacing: '-0.03em',
          color: 'rgba(225,29,72,0.14)',
          transform: `translate3d(${wmX}px, 0, 0)`,
        }}
      >
        RX-0 UNICORN &nbsp;&nbsp; LONDO BELL &nbsp;&nbsp; EX01 &nbsp;&nbsp; RX-0 UNICORN
      </div>

      {/* Masked 2-Phase Headline -> CTA Swap (ZERO ghosting!) */}
      <div
        style={{
          position: 'absolute',
          left: 74,
          top: 324,
          width: 796,
          height: 290,
          overflow: 'hidden',
          zIndex: 40,
        }}
      >
        <div style={{position: 'absolute', inset: 0, transform: `translate3d(0, ${yA}px, 0)`}}>
          <div style={{fontFamily: 'PromptSB, sans-serif', fontSize: 46, color: '#CBD5E1', lineHeight: 1.24}}>
            ตัวแบกกล่อง EX01
          </div>
          <div
            style={{
              fontFamily: 'KanitEB, sans-serif',
              fontSize: 98,
              color: '#FFFFFF',
              lineHeight: 1.12,
              textShadow: '0 8px 30px rgba(225,29,72,0.5)',
            }}
          >
            บอสตัวจริง
          </div>
          <div
            style={{
              width: 280,
              height: 8,
              marginTop: 12,
              borderRadius: 4,
              background: 'linear-gradient(90deg, #E11D48, #F5B841)',
            }}
          />
        </div>

        <div style={{position: 'absolute', inset: 0, transform: `translate3d(0, ${yB}px, 0)`}}>
          <div style={{fontFamily: 'PromptSB, sans-serif', fontSize: 46, color: '#CBD5E1', lineHeight: 1.24}}>
            ตอนหน้าอยากดูตัวไหน
          </div>
          <div
            style={{
              fontFamily: 'KanitEB, sans-serif',
              fontSize: 92,
              color: '#F5B841',
              lineHeight: 1.12,
              textShadow: '0 8px 28px rgba(0,0,0,0.75)',
            }}
          >
            เมนต์บอกเลย!
          </div>
          <div
            style={{
              display: 'inline-block',
              marginTop: 14,
              padding: '8px 22px',
              borderRadius: 10,
              background: '#E11D48',
              color: '#FFFFFF',
              fontFamily: 'KanitB, sans-serif',
              fontSize: 27,
              letterSpacing: '0.04em',
            }}
          >
            @tk.tabletop · GUNDAM ASSEMBLE
          </div>
        </div>
      </div>

      {/* Squad summary bar kept safely inside X: 74-870, Y: 636 */}
      <div
        style={{
          position: 'absolute',
          left: 74,
          top: 636,
          width: 796,
          padding: '15px 24px',
          borderRadius: 16,
          background: 'rgba(12,18,32,0.92)',
          border: '1.5px solid rgba(245,184,65,0.55)',
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center',
          zIndex: 35,
          boxShadow: '0 14px 32px rgba(0,0,0,0.65)',
        }}
      >
        <span style={{fontFamily: 'KanitEB, sans-serif', fontSize: 27, color: '#FFFFFF'}}>
          EX01 FULL BOX SQUAD
        </span>
        <span style={{fontFamily: 'KanitEB, sans-serif', fontSize: 27, color: '#F5B841'}}>
          10 + 5 + 7 = 22 VP
        </span>
      </div>

      {/* Distinct Visual #6: Full-Color 3-Unit EX01 Squad at authentic relative scale (38mm << 53mm < 72mm!) */}
      <div
        style={{
          position: 'absolute',
          left: 20,
          top: 860,
          width: 1040,
          height: 780,
          zIndex: 25,
        }}
      >
        {/* Glowing platform halo */}
        <div
          style={{
            position: 'absolute',
            left: 110,
            top: 525,
            width: 820,
            height: 150,
            borderRadius: '50%',
            background: 'radial-gradient(ellipse, rgba(225,29,72,0.42) 0%, rgba(56,189,248,0.16) 45%, transparent 72%)',
            filter: 'blur(12px)',
          }}
        />

        {/* Torohachi (38mm XS — left) */}
        <div
          style={{
            position: 'absolute',
            left: 34,
            bottom: 132,
            width: 280,
            transform: `translate3d(0, ${interpolate(uLeft, [0, 1], [120, 0])}px, 0) scale(${uLeft})`,
            filter: 'drop-shadow(0 20px 30px rgba(0,0,0,0.85))',
          }}
        >
          <Img src={staticFile('images/torohachi.png')} style={{width: '100%', height: 'auto'}} />
        </div>

        {/* Delta Plus (53mm S — right) */}
        <div
          style={{
            position: 'absolute',
            right: 26,
            bottom: 128,
            width: 410,
            transform: `translate3d(0, ${interpolate(uRight, [0, 1], [120, 0])}px, 0) scale(${uRight})`,
            filter: 'drop-shadow(0 22px 34px rgba(0,0,0,0.85))',
          }}
        >
          <Img src={staticFile('images/delta-plus.png')} style={{width: '100%', height: 'auto'}} />
        </div>

        {/* Unicorn Gundam (72mm L — center hero) */}
        <div
          style={{
            position: 'absolute',
            left: '48%',
            bottom: 112,
            width: 605,
            transform: `translate(-50%, ${interpolate(uCenter, [0, 1], [130, 0])}px) scale(${uCenter})`,
            filter: 'drop-shadow(0 28px 46px rgba(0,0,0,0.9)) drop-shadow(0 0 36px rgba(225,29,72,0.42))',
            zIndex: 5,
          }}
        >
          <Img src={staticFile('images/unicorn-color.png')} style={{width: '100%', height: 'auto'}} />
        </div>
      </div>
    </AbsoluteFill>
  );
};
