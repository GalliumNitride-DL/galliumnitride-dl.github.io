import type {SidebarsConfig} from '@docusaurus/plugin-content-docs';

// Stable IDs keep the same page selected when the reader switches languages.
const sections = [
  ['Getting started', ['guide','guide-start','guide-editor','guide-touch','guide-files']],
  ['Building a scene', ['guide-models','guide-materials','guide-water','guide-particles','guide-post-processing','guide-shader-lab']],
  ['Animation and gameplay', ['guide-keyframes','guide-curves','guide-properties','guide-checkpoints']],
  ['Shader Graph', ['shader-graph','shader-graph-examples','shader-graph-types','shader-graph-performance']],
  ['Node library', ['shader-graph-nodes', ...['input','geometry','math','range','trigonometry','logic','vector','color','texture','uv','procedural','derivative','output'].map(name => 'shader-graph-nodes-' + name)]],
  ['Scripting', ['scripting','scripting-first-script','scripting-examples','scripting-script-lab','scripting-lifecycle','scripting-context','scripting-objects','scripting-commands','scripting-helpers','scripting-checkpoints','scripting-limits']],
  ['Automation', ['automation']],
] as const;

const sidebars: SidebarsConfig = {
  creator: sections.map(([label, items], index) => ({
    type: 'category' as const, label, collapsed: index > 0, items: [...items],
  })),
};
export default sidebars;
