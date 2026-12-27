import type {SidebarsConfig} from '@docusaurus/plugin-content-docs';
import advanced from './data/advanced-sidebar.json';
import scripting from './data/scripting-sidebar.json';
import catalog from './data/graph-catalog.json';

// A category title opens its own overview. The arrow only expands the branch.
type Items = Exclude<SidebarsConfig[string], Record<string,unknown>>;
const section = (label:string, id:string, items:Items, collapsed=true) => ({
  type:'category' as const, label, link:{type:'doc' as const, id}, items, collapsed,
});
const categories = ['Input','Geometry','Math','Range','Trigonometry','Logic','Vector','Color',
  'Texture','UV','Procedural','Derivative','Output'];
const known = new Set(catalog.nodes.map(n=>n.category.toLowerCase()));
if (categories.length!==known.size || categories.some(c=>!known.has(c.toLowerCase())))
  throw Error('Update the Node Library categories to match the exported catalog.');

const sidebars: SidebarsConfig = {
  creator: [
    'guide',
    section('Get Started','guide-beginner',[
      'guide-beginner-about','guide-start','guide-beginner-objects',
      'guide-beginner-animation','guide-beginner-pyramid','guide-beginner-next',
    ],false),
    section('Advanced Topics','guide-advanced',advanced as Items),
    section('Sample Levels','guide-samples',[
      'guide-samples-model','guide-samples-particle','guide-shader-lab','scripting-script-lab',
    ]),
  ],
  shaderGraph: [
    'shader-graph', 'shader-graph-types', 'shader-graph-performance',
    section('Node Library','shader-graph-nodes',
      categories.map(category=>'shader-graph-nodes-'+category.toLowerCase()),false),
  ],
  scripting: scripting as Items,
  automation: [
    'automation',
    section('Agent Workflows','mcp-workflow',['mcp-connection','mcp-skills','mcp-tools'],false),
  ],
};
export default sidebars;
