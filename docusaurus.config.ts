import type {Config} from '@docusaurus/types';
import type {Options, ThemeConfig} from '@docusaurus/preset-classic';
import pkg from './package.json';
import {themes} from 'prism-react-renderer';

const current = pkg.version.split('.').slice(0, 2).join('.');

const config: Config = {
  title: 'DLFC Docs', tagline: 'Creator guides and references for DLFC UGC',
  url: 'https://galliumnitride-dl.github.io', baseUrl: '/', trailingSlash: true,
  organizationName: 'GalliumNitride-DL', projectName: 'galliumnitride-dl.github.io',
  favicon: 'brand.svg', staticDirectories: ['static', '.generated/static'],
  onBrokenLinks: 'throw', onBrokenAnchors: 'throw',
  markdown: {format: 'md', hooks: {onBrokenMarkdownLinks: 'throw', onBrokenMarkdownImages: 'throw'}},
  i18n: {
    defaultLocale: 'en', locales: ['en', 'zh-Hans'], path: '.generated/i18n',
    localeConfigs: {en: {label: 'English', htmlLang: 'en-US'}, 'zh-Hans': {label: '简体中文'}},
  },
  presets: [['classic', {
    docs: {
      path: '.generated/docs', routeBasePath: '/', sidebarPath: './sidebars.ts',
      lastVersion: 'current', versions: {current: {label: current, banner: 'none', path: '/'}},
      showLastUpdateAuthor: false, showLastUpdateTime: false,
    },
    blog: false, theme: {customCss: './src/css/custom.css'},
    sitemap: {changefreq: 'weekly', priority: 0.5},
  } satisfies Options]],
  themeConfig: {
    colorMode: {defaultMode: 'dark', respectPrefersColorScheme: false},
    docs: {sidebar: {autoCollapseCategories: false}},
    navbar: {
      title: 'DLFC Docs', logo: {src: 'brand.svg', alt: ''},
      items: [
        {type: 'docSidebar', sidebarId: 'creator', label: 'Manual', position: 'left'},
        {type: 'docSidebar', sidebarId: 'shaderGraph', label: 'Shader Reference', position: 'left'},
        {type: 'docSidebar', sidebarId: 'scripting', label: 'Scripting Reference', position: 'left'},
        {type: 'docSidebar', sidebarId: 'automation', label: 'MCP', position: 'left'},
        {type: 'search', position: 'right'},
        {type: 'docsVersionDropdown', position: 'right', className: 'edition-switch'},
        {type: 'localeDropdown', position: 'right'},
      ],
    },
    prism: {theme: themes.github, darkTheme: themes.vsDark, additionalLanguages: ['lua', 'hlsl', 'json', 'bash']},
    tableOfContents: {minHeadingLevel: 2, maxHeadingLevel: 3},
  } satisfies ThemeConfig,
};
export default config;
