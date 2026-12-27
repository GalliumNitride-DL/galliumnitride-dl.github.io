import React from 'react';
import Link from '@docusaurus/Link';
import useDocusaurusContext from '@docusaurus/useDocusaurusContext';
import Course from './Course';

export function useChinese() {
  return useDocusaurusContext().i18n.currentLocale === 'zh-Hans';
}
const lines = {
  arrow:'M4 12h16m-7-7 7 7-7 7',
  diagonal:'M5 19 19 5M6 5h13v13',
  search:'M20 20l-5-5M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0Z',
  gallery:'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z',
  download:'M12 3v12m-5-5 5 5 5-5M4 15v5h16v-5',
  book:'M12 6C9 4 5 4 2 5v14c3-1 7-1 10 1 3-2 7-2 10-1V5c-3-1-7-1-10 1v14',
  code:'m7 7-5 5 5 5M17 7l5 5-5 5M14 4l-4 16',
  graph:'M2 3h7v6H2zM15 15h7v6h-7zM9 6c8 0-1 12 6 12M2 18h5m-2-2 2 2-2 2m10-14h6m-2-2 2 2-2 2',
  agent:'M4 7h16a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V9a2 2 0 0 1 2-2ZM7 12v3m10-3v3M12 7V3h3',
  close:'M5 5l14 14M5 19 19 5',
};
export function Icon({name, size=20}:{name:keyof typeof lines,size?:number}) {
  return <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke="currentColor"
    strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden="true">
    <path d={lines[name]}/>
  </svg>;
}
const labs = [
  ['Shader Lab', 'Shader Lab.png','/guide/shader-lab/', 'Blend two normal maps, light a glass shell, and filter the scene by depth.', '混合两层法线贴图，制作玻璃外壳，再按场景深度调色。'],
  ['Particle Lab', 'Particle Lab.png','/guide/samples/particle/', 'Explore bursts, collisions, and a force field across three particle displays.', '通过三组粒子展示，探索爆发、碰撞和力场。'],
  ['Model Lab', 'Model Lab Scene.png','/guide/samples/model/', 'Inspect a single FBX model in two poses with shared materials.', '查看同一 FBX 模型如何复用材质，并为两组实例设置不同姿态。'],
  ['Script Lab','', '/scripting/script-lab/', 'Follow three signals to a moving bridge and rewind to a Crown.', '跟踪三次信号如何升起桥梁，再回到皇冠存档点。'],
];
export function Gallery({compact=false}:{compact?:boolean}) {
  const cn=useChinese();
  return <div className={'lab-grid'+(compact?' compact':'')}>
    {labs.map(([label,image,path,en,zh])=>
      <article className="lab-card" key={label}>
        <Link className="lab-link" to={path}>
          <div className="lab-image">{image ?
            <img src={'/samples/'+encodeURIComponent(image)} alt="" loading="lazy"/> : <Course/>}</div>
          <div className="lab-text"><h3>{label}<Icon name="arrow" size={18}/></h3>
          {!compact && <p>{cn?zh:en}</p>}</div>
        </Link>
        {!compact && <div className="lab-download"><a download href={'/samples/'+encodeURIComponent(label)+'.dlfclevel'}>
          <Icon name="download" size={16}/>{cn?'下载关卡包':'Download bundle'}</a>
          <Link to={path}>{cn?'阅读指南':'Walkthrough'}</Link></div>}
      </article>)}
  </div>;
}
export function Foot() {
  const cn=useChinese();
  return <footer className="foot"><div className="frame">
    <span>DLFC UGC <b>/</b> Alpha 0.5</span>
    <Link to="/guide/files/">{cn?'保存与兼容性':'Saving and compatibility'}</Link>
    <Link to="/mcp/skills/">{cn?'智能体技能':'Agent skills'}</Link>
  </div></footer>;
}
