// Customize repository identity, file scope and optional features here.
window.EXPLORER_CONFIG = {
  "repository": {
    "owner": "JeffStallard",
    "name": "Digital-Asset-Management",
    "branch": "main"
  },
  "portfolioPath": "portfolio-site/src/Portfolio",
  "excludePrefixes": [
    "docs/",
    "portfolio-site/",
    ".github/",
    ".openai/"
  ],
  "excludeFiles": [
    ".gitignore"
  ],
  "showMilestones": false,
  "coverageNote": "Archived portfolio sample files are included; Explorer website source files are excluded.",
  "fileSummaries": [
    {
      "path": "README.md",
      "exact": true,
      "summary": "Repository purpose, project phases, and guidance for managing the work."
    },
    {
      "path": "Tasks import.csv",
      "summary": "The task list imported from the spreadsheet. A dated reference, separate from the live issues."
    },
    {
      "path": "Overview import.csv",
      "summary": "The original project overview and progress by phase, captured at migration."
    },
    {
      "path": "Migration manifest.json",
      "summary": "The mapping between original spreadsheet tasks and their GitHub issues."
    }
  ]
};
