import React from 'react';
import {interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';

interface KineticHeaderProps {
  topText: string;
  bottomText: string;
  accentColor?: string;
  topColor?: string;
  bottomColor?: string;
  bottomSize?: number;
  instantFrame0?: boolean;
  startDelay?: number;
  showBar?: boolean;
  barWidth?: number;
  topPx?: number;
}

export const KineticHeader: React.FC<KineticHeaderProps> = ({
  topText,
  bottomText,
  accentColor = '#E11D48',
  topColor = '#CBD5E1',
  bottomColor = '#FFFFFF',
  bottomSize = 86,
  instantFrame0 = false,
  startDelay = 0,
  showBar = true,
  barWidth = 220,
  topPx = 304,
}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();

  const sTop = instantFrame0
    ? 1
    : spring({frame: frame - startDelay, fps, config: {damping: 20, stiffness: 210}});
  const sBot = instantFrame0
    ? 1
    : spring({frame: frame - startDelay - 4, fps, config: {damping: 17, stiffness: 190}});
  const sBar = spring({
    frame: frame - (instantFrame0 ? 2 : startDelay + 8),
    fps,
    config: {damping: 22, stiffness: 180},
  });

  const yTop = interpolate(sTop, [0, 1], [54, 0]);
  const yBot = interpolate(sBot, [0, 1], [96, 0]);

  return (
    <div
      style={{
        position: 'absolute',
        left: 74,
        top: topPx,
        width: 796,
        zIndex: 40,
      }}
    >
      <div style={{overflow: 'hidden', paddingTop: 6, paddingBottom: 8, marginTop: -6, marginBottom: -8}}>
        <div
          style={{
            fontFamily: 'PromptSB, sans-serif',
            fontSize: 44,
            lineHeight: 1.24,
            letterSpacing: '-0.015em',
            color: topColor,
            transform: `translate3d(0, ${yTop}px, 0)`,
            opacity: instantFrame0 ? 1 : sTop,
            textShadow: '0 4px 18px rgba(0,0,0,0.65)',
          }}
        >
          {topText}
        </div>
      </div>

      <div style={{overflow: 'hidden', paddingTop: 8, paddingBottom: 10, marginTop: -4, marginBottom: -10}}>
        <div
          style={{
            fontFamily: 'KanitEB, sans-serif',
            fontSize: bottomSize,
            lineHeight: 1.12,
            letterSpacing: '-0.025em',
            whiteSpace: 'pre-line',
            color: bottomColor,
            transform: `translate3d(0, ${yBot}px, 0)`,
            opacity: instantFrame0 ? 1 : sBot,
            textShadow: '0 8px 28px rgba(0,0,0,0.72)',
          }}
        >
          {bottomText}
        </div>
      </div>

      {showBar && (
        <div
          style={{
            width: barWidth,
            height: 7,
            marginTop: 12,
            borderRadius: 4,
            background: `linear-gradient(90deg, ${accentColor} 0%, #F5B841 100%)`,
            transformOrigin: '0% 50%',
            transform: `scaleX(${Math.max(0.01, sBar)})`,
            boxShadow: `0 0 18px ${accentColor}88`,
          }}
        />
      )}
    </div>
  );
};
