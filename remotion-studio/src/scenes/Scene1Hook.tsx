import React from 'react';
import {AbsoluteFill, Img, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import {KineticHeader} from '../components/KineticHeader';
import {TacticalBackdrop} from '../components/TacticalBackdrop';

export const Scene1Hook: React.FC = () => {
  const frame = useCurrentFrame();
  const {fps, durationInFrames} = useVideoConfig();

  const camScale = interpolate(frame, [0, durationInFrames], [1.0, 1.055], {extrapolateRight: 'clamp'});
  const unitSettle = spring({frame, fps, config: {damping: 20, stiffness: 170}});
  const unitY = interpolate(unitSettle, [0, 1], [16, 0]);
  const ringRot = frame * 0.48;
  const ringPulse = 1 + 0.03 * Math.sin(frame / 14);
  const badgePop = spring({frame: frame - 10, fps, config: {damping: 16, stiffness: 200}});

  return (
    <AbsoluteFill>
      <TacticalBackdrop
        accent="#E11D48"
        accentSecondary="#F5B841"
        glowX={50}
        glowY={65}
        tagLeft="EX01 // RX-0 · UNIT DOSSIER"
        tagRight="10 VP · 14 HP"
      />

      {/* Giant glowing Psycho-Frame orbital ring */}
      <svg
        width={1080}
        height={1920}
        style={{position: 'absolute', inset: 0, transform: `scale(${camScale})`, transformOrigin: '50% 62%'}}
      >
        <g transform={`translate(495 1230) scale(${ringPulse}) rotate(${ringRot})`}>
          <circle cx={0} cy={0} r={345} fill="none" stroke="rgba(225,29,72,0.55)" strokeWidth={4} strokeDasharray="14 22" />
          <circle cx={0} cy={0} r={300} fill="none" stroke="rgba(245,184,65,0.38)" strokeWidth={2} />
          <circle cx={0} cy={-345} r={9} fill="#F5B841" />
          <circle cx={345} cy={0} r={7} fill="#E11D48" />
        </g>
        <circle cx={495} cy={1230} r={245} fill="rgba(225,29,72,0.16)" stroke="rgba(225,29,72,0.45)" strokeWidth={2} />
      </svg>

      {/* Instant Frame-0 Full-Color Unicorn Gundam Hero */}
      <div
        style={{
          position: 'absolute',
          left: 55,
          top: 840,
          width: 900,
          transform: `scale(${camScale}) translate3d(0, ${unitY}px, 0)`,
          transformOrigin: '50% 60%',
          filter: 'drop-shadow(0 28px 46px rgba(0,0,0,0.8)) drop-shadow(0 0 38px rgba(225,29,72,0.35))',
        }}
      >
        <Img src={staticFile('images/unicorn-color.png')} style={{width: '100%', height: 'auto'}} />
      </div>

      {/* Stat pill tag below headline */}
      <div
        style={{
          position: 'absolute',
          left: 74,
          top: 562,
          display: 'inline-flex',
          alignItems: 'center',
          gap: 12,
          padding: '9px 22px',
          borderRadius: 10,
          background: 'rgba(225,29,72,0.2)',
          border: '1.5px solid rgba(225,29,72,0.75)',
          fontFamily: 'KanitB, sans-serif',
          fontSize: 27,
          color: '#FFFFFF',
          transform: `scale(${interpolate(badgePop, [0, 1], [0.88, 1])})`,
          opacity: badgePop,
        }}
      >
        <span style={{color: '#F5B841'}}>DESTROY MODE</span>
        <span style={{opacity: 0.5}}>·</span>
        <span>SCALE 1/360</span>
      </div>

      <KineticHeader
        topText="Unicorn Gundam ไม่ได้โหดเพราะ"
        bottomText="ยิงแรง"
        bottomSize={106}
        accentColor="#E11D48"
        barWidth={240}
        instantFrame0
        topPx={314}
      />
    </AbsoluteFill>
  );
};
