import React from 'react';
import {AbsoluteFill, Composition, Easing, OffthreadVideo, interpolate, registerRoot, staticFile, useCurrentFrame} from 'remotion';

// Comparison of a deliberately restrained camera move over the same 15s Manim excerpt.
// No extra text, no fake code capture, no content replacements.
const Pilot=()=>{
 const f=useCurrentFrame();
 const zoom=interpolate(f,[0,85,150,240,350,449],[1,1.035,1.035,1,1.025,1],{easing:Easing.inOut(Easing.quad),extrapolateLeft:'clamp',extrapolateRight:'clamp'});
 return <AbsoluteFill style={{backgroundColor:'#121310',overflow:'hidden'}}>
   <AbsoluteFill style={{transform:`scale(${zoom})`,transformOrigin:'50% 52%'}}>
     <OffthreadVideo src={staticFile('manim-excerpt.mp4')} muted style={{width:'100%',height:'100%',objectFit:'contain'}}/>
   </AbsoluteFill>
 </AbsoluteFill>;
};
const Root=()=> <Composition id="Lab001Pilot" component={Pilot} durationInFrames={450} fps={30} width={1080} height={1920}/>;
registerRoot(Root);
