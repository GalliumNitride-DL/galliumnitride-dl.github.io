import React from 'react';
import {useLatestVersion} from '@docusaurus/plugin-content-docs/client';
import Layout from '@theme/Layout';
import Link from '@docusaurus/Link';
import {Gallery,Foot,useChinese} from '../components/Site';

export default function Samples() {
  const cn = useChinese();
  const version = useLatestVersion(undefined).label;
  const title = cn?'示例关卡':'Sample levels';
  const intro = cn?'下载关卡包，在编辑器中选择「文件 → 打开关卡包」。修改前请先另存副本。':
    'Download a bundle and open it with File → Open Bundle in DLFC '+version+'. Choose Save as Bundle and give your copy a new name before editing.';
  return <Layout title={title} description={intro}>
    <main className="samples-page frame"><div className="eyebrow"><span className="eyeline"/>DLFC UGC <span className="alpha">ALPHA {version}</span></div>
      <h1>{title}</h1><p>{intro}</p>
      <Gallery/>
      <p className="sample-note">{cn?'Script Lab 需要在本地审阅脚本并批准执行。':'Script Lab requires local approval after you review its scripts.'}{' '}
        <Link to="/scripting/script-lab/">{cn?'查看运行步骤':'See how to run it'}</Link>
      </p>
    </main><Foot version={version}/>
  </Layout>;
}
