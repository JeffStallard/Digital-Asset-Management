# Docusaurus portfolio

This site lives alongside the existing Repository Explorer in the same repository. The Explorer stays at the repository's GitHub Pages root; the portfolio is published at https://jeffstallard.github.io/Digital-Asset-Management/portfolio-site/.

## Local development

From the repository root:

```sh
cd portfolio-site
npm install
npm start
```

Use Node.js 20 or later (the CI workflow uses Node.js 22). For a production build, run `npm run build`; `npm run serve` previews the generated site.

## Editing content

- `src/pages/about.md` — About
- `src/resume/Jeffrey M Stallard Resume.pdf` — Resume linked from the site navigation and home page; replace this PDF to update the linked resume. The previous `src/pages/resume.md` is retained but no longer linked from the site.
- `src/pages/portfolio.md` — Portfolio and links to existing files in `src/Portfolio/`
- `blog/YYYY-MM-DD-title.md` — blog posts
- `src/pages/index.jsx` — home
- `src/css/custom.css` — theme
- `docusaurus.config.js` — navigation and site settings

The starter blog contains a short introductory note, not a full-length article. Add new Markdown files with title and slug front matter to publish more posts. The portfolio links are maintained on the Portfolio page; the Repository Explorer remains the dynamically updated file index.

## GitHub Pages deployment

In repository Settings > Pages, select GitHub Actions as Source. Then run the existing **Build and publish portfolio and explorer** workflow from the Actions tab (Run workflow, main). It combines the existing `docs/` website at the root with the Docusaurus build under `portfolio-site/`; it copies assets from `src/Portfolio/` and `src/resume/` to their existing public paths and does not overwrite source files. Future pushes to main rebuild and publish both sites automatically.

If the workflow cannot deploy, restore Settings > Pages > Deploy from a branch > main > /docs to restore the prior branch-based Explorer publishing configuration.
