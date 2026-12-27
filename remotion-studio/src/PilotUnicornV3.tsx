import React from 'react';
import {AbsoluteFill, Audio, staticFile} from 'remotion';
import {TransitionSeries, springTiming} from '@remotion/transitions';
import {slide} from '@remotion/transitions/slide';
import {wipe} from '@remotion/transitions/wipe';
import {loadThaiFonts} from './fonts';
import timings from './pilotTimings.json';
import {Scene1Hook} from './scenes/Scene1Hook';
import {Scene2BoxVP} from './scenes/Scene2BoxVP';
import {Scene3ResponseLock} from './scenes/Scene3ResponseLock';
import {Scene4BeamMagnum} from './scenes/Scene4BeamMagnum';
import {Scene5TimelineCaveat} from './scenes/Scene5TimelineCaveat';
import {Scene6SquadClimax} from './scenes/Scene6SquadClimax';

loadThaiFonts();

const TRANS = timings.transFrames;
const transTiming = springTiming({config: {damping: 200}, durationInFrames: TRANS});

export const PilotUnicornV3: React.FC = () => {
  const d = timings.beatDurFrames;
  const c = timings.cueFrames;

  return (
    <AbsoluteFill style={{backgroundColor: '#070B14'}}>
      <Audio src={staticFile('audio/pilot-v3-audio.wav')} />

      <TransitionSeries>
        {/* B01: Full-Color Unicorn Awakening */}
        <TransitionSeries.Sequence durationInFrames={d[0] + TRANS}>
          <Scene1Hook />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={slide({direction: 'from-bottom'})} timing={transTiming} />

        {/* B02: Official EX01 Box Cover + VP Comparison Bars */}
        <TransitionSeries.Sequence durationInFrames={d[1] + TRANS}>
          <Scene2BoxVP />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={slide({direction: 'from-right'})} timing={transTiming} />

        {/* B03: Enemy Char's Zaku II + RESPONSE Lockdown UI */}
        <TransitionSeries.Sequence durationInFrames={d[2] + TRANS}>
          <Scene3ResponseLock badgeFrame={c.b03_badge} />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={wipe({direction: 'from-left'})} timing={transTiming} />

        {/* B04: Tactical 4-Hex Range + 8x D10 Cascade + Ally Buff Link */}
        <TransitionSeries.Sequence durationInFrames={d[3] + TRANS}>
          <Scene4BeamMagnum specFrame={c.b04_spec} />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={slide({direction: 'from-bottom'})} timing={transTiming} />

        {/* B05: Animated Timeline Track (TL 1 -> TL 2 -> TL 3) */}
        <TransitionSeries.Sequence durationInFrames={d[4] + TRANS}>
          <Scene5TimelineCaveat p1Frame={c.b05_p1} p2Frame={c.b05_p2} />
        </TransitionSeries.Sequence>
        <TransitionSeries.Transition presentation={slide({direction: 'from-right'})} timing={transTiming} />

        {/* B06: Full-Color 22 VP EX01 3-Unit Trio + Masked CTA Swap */}
        <TransitionSeries.Sequence durationInFrames={d[5]}>
          <Scene6SquadClimax swapFrame={c.b06_swap} />
        </TransitionSeries.Sequence>
      </TransitionSeries>
    </AbsoluteFill>
  );
};
