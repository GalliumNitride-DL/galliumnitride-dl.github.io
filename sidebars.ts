import type {SidebarsConfig} from '@docusaurus/plugin-content-docs';
import catalog from './data/graph-catalog.json';

const nodeCategories = ['Input', 'Geometry', 'Math', 'Range', 'Trigonometry', 'Logic', 'Vector', 'Color', 'Texture', 'UV', 'Procedural', 'Derivative', 'Output'];
const nodeSections = nodeCategories.map((category) => ({type: 'category' as const, label: category, link: {type: 'doc' as const, id: `shader-graph-nodes-${category.toLowerCase()}`}, items: catalog.nodes.filter((node) => node.category.toLowerCase() === category.toLowerCase()).map((node) => ({type: 'link' as const, label: node.name, href: `/shader-graph/nodes/${category.toLowerCase()}/#${node.kind}`}))}));
const creator = [{type: 'category' as const, label: 'Start here', collapsed: false, items: ['guide', 'guide-start']}, {type: 'category' as const, label: 'Reference', items: ['guide-objects', 'guide-interface', 'guide-editor', 'guide-touch', 'guide-files', 'guide-models', 'guide-materials', 'guide-water', 'guide-particles', 'guide-post-processing', 'guide-shader-lab', 'guide-keyframes', 'guide-curves', 'guide-checkpoints', 'guide-properties']}];
const shaderGraph = ['shader-graph', 'shader-graph-examples', 'shader-graph-types', 'shader-graph-performance', 'shader-graph-nodes', ...nodeSections];
const scripting = ['scripting', 'scripting-first-script', 'scripting-examples', 'scripting-script-lab', 'scripting-lifecycle', 'scripting-context', 'scripting-objects', 'scripting-commands', 'scripting-helpers', 'scripting-checkpoints', 'scripting-limits'];
const sidebars: SidebarsConfig = {creator, shaderGraph, scripting, automation: ['automation']};
export default sidebars;