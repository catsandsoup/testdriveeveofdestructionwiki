// Dynamically configure baseUrl and url:
// - Vercel / local development / custom domain: baseUrl = '/'
// - GitHub Pages CI without Vercel: baseUrl = '/testdriveeveofdestructionwiki/' (or env BASE_URL)
const isVercel = Boolean(process.env.VERCEL);
const isGitHubActions = Boolean(process.env.GITHUB_ACTIONS && !isVercel);
const baseUrl = process.env.BASE_URL || (isGitHubActions ? '/testdriveeveofdestructionwiki/' : '/');
const url = process.env.SITE_URL || (isVercel ? 'https://testdriveeveofdestructionwiki.vercel.app' : 'https://catsandsoup.github.io');

module.exports = {
  title: 'Test Drive: Eve of Destruction Dev Wiki',
  tagline: 'Engine Architecture, Proprietary Formats, Modding & Context7 MCP Reference',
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
      href: 'https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=JetBrains+Mono:wght@400;600;700&family=Permanent+Marker&family=Russo+One&display=swap',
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
      title: 'EOD DEV WIKI',
      logo: {
        alt: 'Test Drive: Eve of Destruction Logo',
        src: 'img/logo.svg',
      },
      items: [
        { to: '/start-here/01-project-overview', label: 'Start Here', position: 'left' },
        { to: '/guides/01-decompiling-with-eod-diff', label: 'Guides', position: 'left' },
        { to: '/systems/01-core-memory-and-cooker', label: 'Systems', position: 'left' },
        { to: '/formats/01-0tsr-archives', label: 'Formats', position: 'left' },
        { to: '/reference/01-src-file-directory', label: 'Reference', position: 'left' },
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
          title: 'Start & Guides',
          items: [
            { label: 'Project Overview', to: '/start-here/01-project-overview' },
            { label: 'Documentation Map (Find My Task)', to: '/start-here/03-documentation-map' },
            { label: 'NASCAR ISO → EOD Pipeline', to: '/guides/05-nascar-iso-to-eod-pipeline' },
            { label: 'Infrastructure (GitHub, Oracle, Supabase)', to: '/guides/06-infrastructure-and-self-hosting' },
          ],
        },
        {
          title: 'Systems & Formats',
          items: [
            { label: 'PS2 GS/VU → Plume → PBR', to: '/systems/02-rendering-ps2-to-plume' },
            { label: 'Online, Joint Play & Streaming', to: '/systems/07-online-joint-play-and-streaming' },
            { label: '0TSR Archives & EODCOOK v9', to: '/formats/01-0tsr-archives' },
            { label: 'Mods, Liveries & Saves', to: '/formats/08-mods-liveries-and-saves' },
          ],
        },
        {
          title: 'Reference & Context7',
          items: [
            { label: 'src/ File Directory', to: '/reference/01-src-file-directory' },
            { label: 'Symbols, HLE & Decomp', to: '/reference/05-decomp-modules-and-symbols' },
            { label: 'Knowledge Index (JSON)', href: 'pathname:///knowledge-index.json' },
            { label: '3,961-Asset Manifest (JSON)', href: 'pathname:///asset-remaster-manifest.json' },
            { label: 'LLM Entry Point (llms.txt)', href: 'pathname:///llms.txt' },
          ],
        },
      ],
      copyright: `Test Drive: Eve of Destruction • Native PC/Mac Remaster, Proprietary Formats & Modding Documentation.`,
    },
  },
};
