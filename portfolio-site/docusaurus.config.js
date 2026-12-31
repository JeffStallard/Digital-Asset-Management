// @ts-check
const config = {
  title: 'Jeffrey M Stallard',
  tagline: 'Technical writing • Documentation strategy • Knowledge management',
  favicon: 'img/favicon.svg',
  url: 'https://jeffstallard.github.io',
  baseUrl: '/Digital-Asset-Management/portfolio-site/',
  organizationName: 'JeffStallard',
  projectName: 'Digital-Asset-Management',
  trailingSlash: true,
  onBrokenLinks: 'throw',
  i18n: {defaultLocale: 'en', locales: ['en']},
  presets: [
    ['classic', {
      docs: false,
      blog: {
        path: 'blog',
        routeBasePath: 'blog',
        blogTitle: 'Blog',
        blogDescription: 'Writing, information architecture, and documentation operations.',
        blogSidebarTitle: 'Recent posts',
        showReadingTime: true,
        onInlineTags: 'ignore',
        onInlineAuthors: 'ignore',
        onUntruncatedBlogPosts: 'ignore',
      },
      theme: {customCss: './src/css/custom.css'},
    }],
  ],
  themeConfig: {
    navbar: {
      title: 'Jeffrey M Stallard',
      items: [
        {to: '/about/', label: 'About', position: 'left'},
        {href: 'https://jeffstallard.github.io/Digital-Asset-Management/resume/Jeffrey%20M%20Stallard%20Resume.pdf', label: 'Resume', position: 'left'},
        {to: '/portfolio/', label: 'Portfolio', position: 'left'},
        {to: '/blog/', label: 'Blog', position: 'left'},
        {type: 'dropdown', label: 'Repository Explorers', position: 'right', items: [
          {href: 'https://jeffstallard.github.io/Digital-Asset-Management/', label: 'Digital Asset Management'},
          {href: 'https://jeffstallard.github.io/Perryville/', label: 'Perryville'},
        ]},
      ],
    },
    colorMode: {defaultMode: 'light', respectPrefersColorScheme: true},
    footer: {
      style: 'dark',
      links: [
        {title: 'Explore', items: [
          {label: 'About', to: '/about/'}, {label: 'Resume', href: 'https://jeffstallard.github.io/Digital-Asset-Management/resume/Jeffrey%20M%20Stallard%20Resume.pdf'},
          {label: 'Portfolio', to: '/portfolio/'}, {label: 'Blog', to: '/blog/'}, {label: 'Site Map', href: 'https://jeffstallard.github.io/Digital-Asset-Management/site-map.html'},
        ]},
        {title: 'Project', items: [
          {label: 'Digital Asset Management Explorer', href: 'https://jeffstallard.github.io/Digital-Asset-Management/'},
          {label: 'Perryville Explorer', href: 'https://jeffstallard.github.io/Perryville/'},
          {label: 'GitHub', href: 'https://github.com/JeffStallard/Digital-Asset-Management'},
        ]},
      ],
      copyright: 'Jeffrey M Stallard',
    },
  },
};
module.exports = config;
