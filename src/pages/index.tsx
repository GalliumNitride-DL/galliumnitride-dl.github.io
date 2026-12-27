import React from 'react';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import Course from '../components/Course';
import {Foot, Gallery, Icon, useChinese} from '../components/Site';

const guides = [
  ['book','/guide/', 'Editor guide','编辑器指南','Build a path, place a camera, and test your first level.','铺设道路，放置相机，试玩你的第一个关卡。'],
  ['graph','/shader-graph/', 'Shader Graph','着色器图','Create materials and screen filters with 92 nodes.','用 92 种节点制作材质和屏幕滤镜。'],
  ['code','/scripting/', 'Lua scripting','Lua 脚本','Respond to events and keep game logic in sync with checkpoints.','响应游戏事件，让脚本逻辑与存档点同步。'],
  ['agent','/automation/', 'MCP & agents','MCP 与智能体','Connect an agent and explore 24 tools for level editing.','连接智能体，使用 24 个关卡编辑工具。'],
] as const;

export default function Home() {
  const cn=useChinese();
  const title=cn?'创作指南':'Creator Guide';
  const intro=cn?'从第一段道路到完整的节奏关卡，学习如何搭建场景、制作动画和编写脚本。':
    'Build your first level in DLFC UGC. Learn the editor, animate your scene, and bring it to life with shaders and Lua.';
  return <Layout title={title} description={intro}>
    <main className="landing">
      <section className="hero-band">
        <div className="frame hero-frame">
          <div className="hero-copy">
            <div className="eyebrow"><span className="eyeline"/>DLFC UGC <span className="alpha">ALPHA 0.5</span></div>
            <h1>{title}</h1>
            <p>{intro}</p>
            <div className="hero-actions">
              <Link to="/guide/start/" className="action-main">{cn?'开始创作':'Get started'}<Icon name="arrow" size={19}/></Link>
              <Link to="/samples/" className="action-secondary"><Icon name="gallery" size={16}/>{cn?'浏览示例':'Browse samples'}</Link>
            </div>
          </div>
          <div className="route-illustration"><Course/></div>
        </div>
      </section>
      <div className="frame homepage-body">
        <section><div className="section-heading"><h2>{cn?'查阅文档':'Explore the docs'}</h2></div>
          <div className="guide-grid">
            {guides.map(([icon,path,en,zh,desc,cnDesc])=><Link key={icon} className={'guide-link '+icon} to={path}>
              <div className="shortcut"><Icon name={icon} size={28}/><Icon name="diagonal" size={17}/></div>
              <h3>{cn?zh:en}</h3><p>{cn?cnDesc:desc}</p>
            </Link>)}
          </div>
        </section>
        <section><div className="section-heading">
          <h2>{cn?'示例关卡':'Sample levels'}</h2>
          <Link to="/samples/">{cn?'查看全部':'View all samples'}<Icon name="arrow" size={18}/></Link>
        </div><Gallery compact/></section>
      </div>
    </main><Foot/>
  </Layout>;
}
