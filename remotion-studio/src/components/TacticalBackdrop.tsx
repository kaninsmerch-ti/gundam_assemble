import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame} from 'remotion';

interface TacticalBackdropProps {
  accent?: string;
  accentSecondary?: string;
  glowX?: number;
  glowY?: number;
  gridOpacity?: number;
  tagLeft?: string;
  tagRight?: string;
}

export const TacticalBackdrop: React.FC<TacticalBackdropProps> = ({
  accent = '#E11D48',
  accentSecondary = '#38BDF8',
  glowX = 48,
  glowY = 64,
  gridOpacity = 0.08,
  tagLeft = 'EX01 // RX-0',
  tagRight = 'GUNDAM ASSEMBLE',
}) => {
  const frame = useCurrentFrame();
  const shiftY = (frame * 0.55) % 64;
  const pulse = 0.88 + 0.12 * Math.sin(frame / 18);

  return (
    <AbsoluteFill
      style={{
        background: 'linear-gradient(160deg, #070B14 0%, #0D1526 52%, #060911 100%)',
        overflow: 'hidden',
      }}
    >
      {/* Animated subtle tactical grid */}
      <div
        style={{
          position: 'absolute',
          inset: -64,
          transform: `translate3d(0, ${shiftY}px, 0)`,
          backgroundImage: `linear-gradient(rgba(56,189,248,${gridOpacity}) 1px, transparent 1px), linear-gradient(90deg, rgba(56,189,248,${gridOpacity}) 1px, transparent 1px)`,
          backgroundSize: '64px 64px',
        }}
      />

      {/* Primary accent radial glow */}
      <div
        style={{
          position: 'absolute',
          inset: 0,
          opacity: pulse,
          background: `radial-gradient(circle at ${glowX}% ${glowY}%, ${accent}42 0%, ${accent}14 30%, transparent 62%)`,
        }}
      />

      {/* Secondary rim ambient glow */}
      <div
        style={{
          position: 'absolute',
          inset: 0,
          background: `radial-gradient(circle at ${100 - glowX}% 18%, ${accentSecondary}1E 0%, transparent 45%)`,
        }}
      />

      {/* Crisp CAD corner brackets inside safe margin */}
      <svg
        width={1080}
        height={1920}
        style={{position: 'absolute', inset: 0, pointerEvents: 'none'}}
      >
        <polyline points="68,266 68,218 148,218" fill="none" stroke="rgba(255,255,255,0.34)" strokeWidth={2} />
        <polyline points="884,266 884,218 804,218" fill="none" stroke="rgba(255,255,255,0.34)" strokeWidth={2} />
        <line x1={68} y1={1806} x2={884} y2={1806} stroke="rgba(255,255,255,0.14)" strokeWidth={1.5} />
        <circle cx={68} cy={1806} r={3.5} fill={accent} />
        <circle cx={884} cy={1806} r={3.5} fill={accentSecondary} />
      </svg>

      {/* Top compact technical eyebrow (above Band 1, non-critical flavor) */}
      <div
        style={{
          position: 'absolute',
          left: 82,
          top: 226,
          width: 786,
          display: 'flex',
          justifyContent: 'space-between',
          alignItems: 'center',
          fontFamily: 'KanitB, sans-serif',
          fontSize: 18,
          letterSpacing: '0.12em',
          color: 'rgba(226,232,240,0.82)',
          opacity: interpolate(frame, [0, 8], [0.85, 1], {extrapolateRight: 'clamp'}),
        }}
      >
        <span style={{display: 'flex', alignItems: 'center', gap: 10}}>
          <span
            style={{
              width: 9,
              height: 9,
              borderRadius: '50%',
              backgroundColor: accent,
              boxShadow: `0 0 12px ${accent}`,
              display: 'inline-block',
            }}
          />
          {tagLeft}
        </span>
        <span style={{color: accentSecondary, opacity: 0.9}}>{tagRight}</span>
      </div>
    </AbsoluteFill>
  );
};
