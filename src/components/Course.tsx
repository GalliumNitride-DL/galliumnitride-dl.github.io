import React from 'react';

// Orthographic route diagram. One grid step is half a tile in screen space.
// The visible faces are painted from the back of the course toward the viewer.
function block(x:number,y:number,r:number,h:number,i:number,opacity=1) {
  const k=r/2;
  const top = i%3===0?'#3878b6':i%3===1?'#2d6299':'#305b94';
  return <g key={i} transform={`translate(${x} ${y})`} opacity={opacity}>
    <path d={`M${-r} 0 L0 ${k} v${h} l${-r} ${-k}Z`} fill="url(#cliffL)"/>
    <path d={`M0 ${k} L${r} 0 v${h} l${-r} ${k}Z`} fill="url(#cliffR)"/>
    <path d={`M${-r} 0 L0 ${k} ${r} 0 v6 L0 ${k+6} ${-r} 6Z`} fill="#63caff" opacity=".36"/>
    <path d={`M${-r} 0 L0 ${-k} ${r} 0 0 ${k}Z`} fill={top} stroke="#75bff3" strokeWidth=".75"/>
    <path d={`M${-r+2} 0 L0 ${k-1} ${r-2} 0`} fill="none" stroke="#99e9ff" opacity=".36"/>
  </g>;
}
const tiles = [[34,314],[88,287],[142,260],[196,233],[250,260],[304,287],
  [358,260],[412,233],[466,206],[520,233],[574,206],[628,179],[682,152],[736,125]];
const backdrop = [[43,213,23,72],[121,142,28,82],[177,166,24,54],[248,177,45,130],
  [292,155,45,108],[378,86,35,100],[427,112,36,134],[503,115,29,104],[710,274,45,115],
  [639,249,25,140],[85,375,25,65],[589,350,26,67],[556,367,26,54],[362,386,19,69],
  [195,383,33,66],[732,51,19,65],[605,47,12,41],[82,133,8,22]];
export default function Course() {
  return <svg viewBox="-28 0 852 490" aria-hidden="true" focusable="false" className="course">
    <defs>
      <linearGradient id="cliffL" x2="0" y2="1"><stop stopColor="#1a4178"/><stop offset="1" stopColor="#0c234b"/></linearGradient>
      <linearGradient id="cliffR" x2="0" y2="1"><stop stopColor="#2764a6"/><stop offset="1" stopColor="#103561"/></linearGradient>
      <linearGradient id="side" x2="1" y2="0"><stop stopColor="#0fb7cc"/><stop offset=".6" stopColor="#37def4"/><stop offset="1" stopColor="#7dfff8"/></linearGradient>
      <linearGradient id="top" x2=".3" y2="1"><stop stopColor="#fff7ad"/><stop offset="1" stopColor="#ffc957"/></linearGradient>
      <radialGradient id="halo"><stop stopColor="#ffb847" stopOpacity=".36"/><stop offset="1" stopColor="#ffb847" stopOpacity="0"/></radialGradient>
      <pattern id="mesh" patternUnits="userSpaceOnUse" width="108" height="54" x="34" y="314">
        <path d="M0 0L108 54M0 54L108 0" stroke="#85c1fc" strokeWidth=".7" opacity=".24"/>
      </pattern>
      <radialGradient id="fall"><stop offset=".25" stopColor="white"/><stop offset="1" stopColor="white" stopOpacity="0"/></radialGradient>
      <mask id="fade"><ellipse cx="416" cy="228" rx="418" ry="227" fill="url(#fall)"/></mask>
      <filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="10"/></filter>
      <g id="gem">
        <ellipse cy="44" rx="17" ry="6" fill="#102b59" opacity=".5"/>
        <path d="M0 -23L17 0 0 24 -17 0Z" fill="#22edff" filter="url(#soft)"/>
        <path fill="#bfffff" d="M0 -23L-17 0 0 6Z"/><path fill="#5af0fa" d="M0 -23V6L17 0Z"/>
        <path fill="#28b1e4" d="M-17 0L0 24V6Z"/><path fill="#0786d0" d="M17 0L0 24V6Z"/>
        <path d="M-17 0L0 -23 17 0 0 24Z M-17 0L0 6 17 0" fill="none" stroke="#e7ffff" strokeWidth="1.2"/>
      </g>
    </defs>
    <rect width="100%" height="100%" fill="url(#mesh)" mask="url(#fade)"/>
    {backdrop.map(([x,y,r,h],i)=>block(x,y,r,h,100+i,.32+(i%4)*.105))}
    {tiles.map(([x,y],i)=>[x,y,i]).sort((a,b)=>a[1]-b[1]).map(([x,y,i])=>block(x,y,54,66+[34,48,0,20,88,18][i%6],i))}
    <path d="M34 314L196 233 304 287 466 206 520 233 736 125" stroke="#0f2d56" fill="none" strokeWidth="25" strokeLinejoin="miter" opacity=".56"/>
    <path d="M466 206L520 233 736 125" stroke="#83cdec" strokeDasharray="6 10" strokeWidth="3" fill="none"/>
    <path d="M32 311L196 229 304 283 466 202" stroke="#01eaff" fill="none" strokeWidth="27" filter="url(#soft)"/>
    <path d="M32 314L196 232 304 286 466 205" stroke="url(#side)" fill="none" strokeWidth="19"/>
    <path d="M32 304L196 222 304 276 466 195" stroke="#a2ffff" fill="none" strokeWidth="19"/>
    <path d="M32 304L196 222 304 276 466 195" stroke="#efffff" fill="none" strokeWidth="10"/>
    <g transform="translate(466 168)">
      <path fill="#26bbc6" d="M-23 0L0 12V40L-23 28Z"/><path fill="#14e4de" d="M23 0L0 12V40L23 28Z"/>
      <path fill="white" d="M-23 0L0 -12 23 0 0 12Z"/>
      <path d="M-23 0L0 12 23 0" stroke="#c4fff8" fill="none" strokeWidth="2"/>
    </g>
    <use href="#gem" transform="translate(520 189) scale(.9)"/>
    <use href="#gem" transform="translate(574 162) scale(.88)"/>
    <g transform="translate(681 91)">
      <circle r="93" fill="url(#halo)"/>
      <ellipse cy="60" rx="37" ry="14" fill="#ffbc4a" opacity=".68" filter="url(#soft)"/>
      <ellipse cy="60" rx="37" ry="14" fill="none" stroke="#ffdd80" strokeWidth="2"/>
      <path fill="#fd9939" d="M-40 -22L-15 -8 0 -38 16 -8 40 -22 32 20 0 34 -32 20Z"/>
      <path fill="url(#top)" d="M-40 -22L-15 -5 0 -38 16 -5 40 -22 29 9 0 22 -29 9Z"/>
      <path fill="#ffb632" d="M0 -38L16 -5 40 -22 29 9 0 22Z"/>
      <path fill="#ffe885" stroke="#fff0a3" d="M-32 15L0 28 32 15V23L0 37 -32 23Z"/>
      <path fill="#fff" d="M0 -9L7 2 0 13 -7 2Z"/>
      {[-40,0,40].map(x=><circle key={x} cx={x} cy={x?-23:-39} r="5" fill="#fff5b2"/>)}
    </g>
    {[[215,112],[540,81],[320,194],[688,342],[753,202],[483,327],[603,285],[94,242],[369,145]].map(([x,y],i)=>
      <path key={i} transform={`translate(${x} ${y}) scale(${.42+i%3*.26})`} d="M0 -13L2 -2 11 0 2 2 0 13 -2 2 -11 0 -2 -2Z" fill="#b2faff"/>)}
  </svg>;
}
