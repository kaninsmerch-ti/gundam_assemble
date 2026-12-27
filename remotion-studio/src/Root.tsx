import React from 'react';
import {Composition} from 'remotion';
import {PilotUnicornV3} from './PilotUnicornV3';
import timings from './pilotTimings.json';

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id="PilotUnicornV3"
        component={PilotUnicornV3}
        durationInFrames={timings.totalFrames}
        fps={timings.fps}
        width={1080}
        height={1920}
      />
    </>
  );
};
