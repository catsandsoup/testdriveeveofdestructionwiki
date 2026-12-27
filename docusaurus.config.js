// Dynamically configure baseUrl and url:
// - Vercel / local development / custom domain: baseUrl = '/'
// - GitHub Pages CI without Vercel: baseUrl = '/testdriveeveofdestructionwiki/' (or env BASE_URL)
const isVercel = Boolean(process.env.VERCEL);
const isGitHubActions = Boolean(process.env.GITHUB_ACTIONS && !isVercel);
const baseUrl = process.env.BASE_URL || (isGitHubActions ? '/testdriveeveofdestructionwiki/' : '/');
const url = process.env.SITE_URL || (isVercel ? 'https://testdriveeveofdestructionwiki.vercel.app' : 'https://catsandsoup.github.io');

module.exports = {
  title: 'Test Drive: Eve of Destruction Wiki',
  tagline: 'Native PC/Mac Remaster, SLUS_209.10 Decompilation, PBR Graphics & Modding Reference',
  url,
  baseUrl,
  organizationName: 'catsandsoup',
  projectName: 'testdriveeveofdestructionwiki',
  trailingSlash: false,
  favicon: 'img/favicon.svg',
  onBrokenLinks: 'throw',
  onBrokenMarkdownLinks: 'throw',

  stylesheets: [
    {
      href: 'https://fonts.googleapis.com/css2?family=Black+Ops+One&family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;600;700&family=Permanent+Marker&family=Russo+One&family=Teko:wght@500;600;700&display=swap',
      type: 'text/css',
    },
  ],

  presets: [
    [
      'classic',
      {
        docs: {
          routeBasePath: '/',
          sidebarPath: require.resolve('./sidebars.js'),
        },
        blog: false,
        theme: {
          customCss: require.resolve('./src/css/custom.css'),
        },
      },
    ],
  ],

  themeConfig: {
    colorMode: {
      defaultMode: 'dark',
      disableSwitch: false,
      respectPrefersColorScheme: false,
    },
    navbar: {
      title: 'EOD TECH WIKI',
      logo: {
        alt: 'Test Drive: Eve of Destruction Logo',
        src: 'img/logo.svg',
      },
      items: [
        {
          to: '/',
          label: 'Hub',
          position: 'left',
        },
        {
          to: '/retail/SYMBOLS_AND_HLE',
          label: 'Retail & Formats',
          position: 'left',
        },
        {
          to: '/decomp/DECOMP_SUBSYSTEMS',
          label: 'Decomp',
          position: 'left',
        },
        {
          to: '/engine/CPP20_ARCHITECTURE_SPEC',
          label: 'Engine & Online',
          position: 'left',
        },
        {
          to: '/remaster/WRECKFEST2_DEEP_AUDIT_AND_PLAN',
          label: 'PBR Remaster',
          position: 'left',
        },
        {
          to: '/modding/WORKSHOP_SPEC',
          label: 'Modding',
          position: 'left',
        },
        {
          href: 'https://github.com/catsandsoup/testdriveeveofdestructionwiki',
          label: 'GitHub',
          position: 'right',
        },
      ],
    },
    footer: {
      style: 'dark',
      links: [
        {
          title: 'Core Domains',
          items: [
            { label: 'Symbols & HLE Registry', to: '/retail/SYMBOLS_AND_HLE' },
            { label: 'Binary & Cooked Formats', to: '/retail/BINARY_FORMATS' },
            { label: 'Decompiled Subsystems', to: '/decomp/DECOMP_SUBSYSTEMS' },
            { label: 'C++20 Engine Architecture', to: '/engine/CPP20_ARCHITECTURE_SPEC' },
          ],
        },
        {
          title: 'Graphics & Modding',
          items: [
            { label: 'Wreckfest 2 PBR Deep Audit', to: '/remaster/WRECKFEST2_DEEP_AUDIT_AND_PLAN' },
            { label: '3,961-Asset Material Atlas', to: '/remaster/ASSET_REMASTER_ATLAS' },
            { label: 'Workshop & Mod Distribution', to: '/modding/WORKSHOP_SPEC' },
            { label: 'Built-In Game MCP QA Tools', to: '/engine/MCP_QA_TOOLS' },
          ],
        },
        {
          title: 'Context7 & LLM Retrieval',
          items: [
            { label: 'Knowledge Index (JSON)', href: 'pathname:///knowledge-index.json' },
            { label: '3,961-Asset Manifest (JSON)', href: 'pathname:///asset-remaster-manifest.json' },
            { label: 'LLM Entry Point (llms.txt)', href: 'pathname:///llms.txt' },
            { label: 'Full Corpus (llms-full.txt)', href: 'pathname:///llms-full.txt' },
            { label: 'Tags Directory', to: '/tags' },
          ],
        },
      ],
      copyright: `Test Drive: Eve of Destruction • Native PC/Mac Remaster, SLUS_209.10 Decomp & PBR Graphics Technical Wiki.`,
    },
  },
};
