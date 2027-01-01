# Documentation Engineering

A documentation engineering workbench demonstrating content organization, taxonomy, search, migration, repository maintenance, and docs-as-code automation. Formerly Digital Asset Management.

## Initial development priorities

- **Single sourcing:** Design reusable content components, source-of-truth conventions, and a reproducible publishing process.
- **Reporting dashboards:** Surface documentation quality, content health, and publishing status from repository and QA data.

These are planned enhancements to the existing Repository Explorer and publishing workflow, not yet implemented.

## Browse and search

Open the [Repository Explorer](https://jeffstallard.github.io/Doc-Engineering/).

Browse live project tasks and repository files, search issue descriptions and supported text file contents, and filter by open/closed state, file type, or folder. Select a result for a preview and a link to GitHub. Use the project board for workflow statuses and editing.

The browser refreshes public GitHub data on load and when you select Refresh. If GitHub is unavailable or rate limited, it keeps a labeled snapshot available. PDF and Office files are searchable by filename; their contents are not indexed. Archived portfolio assets in `portfolio-site/src/Portfolio` remain included as a demonstration corpus and as legacy compatibility assets at the new site address. Explorer website source in `docs` is excluded from browsing.

The Explorer source is in [docs](docs/). The reusable JavaScript engine reads repository-specific identity, file scope, and optional features from `docs/config.js`. The Perryville project uses the same engine with its own configuration and milestone filter. The [Perryville Explorer](https://jeffstallard.github.io/Perryville/) is published independently. The [professional portfolio](https://jeffstallard.github.io/Portfolio/) is independently maintained in the [Portfolio repository](https://github.com/JeffStallard/Portfolio). Documentation Engineering publishes its own Explorer and retained compatibility assets, with redirects under the current repository's Pages URL. The previous Digital-Asset-Management Pages URL is not automatically redirected by GitHub. To change the professional portfolio or blog, edit the Portfolio repository; a Documentation Engineering deployment no longer deploys it.

## Manage the work

Open the [project backlog](https://github.com/users/JeffStallard/projects/1).

- **Tasks** is the table for reviewing work and changing Status and Phase.
- **Backlog** is the board view of the same tasks. Move a card to change its status.
- Open a task's issue and edit its description to revise the task details.
- Mark finished work Done and close the corresponding issue.

Task titles use plain names. Phase is tracked separately in the project. Unreported means no progress status had been reported; it is distinct from Not started.

## Phases

| Phase | Work area |
| --- | --- |
| 1 | Define scope and requirements |
| 2 | Create accounts and establish the repository |
| 3 | Design taxonomy and metadata |
| 4 | Design layout and navigation |
| 5 | Prepare and migrate content |
| 6 | Implement and manage search |
| 7 | Validate and launch |
| 8 | Maintain and improve |

## Imported tracker

The files in [project-data](project-data/) retain the Tasks and Overview information imported on December 1, 2026. They are reference snapshots. Issues and the project are the working backlog; the snapshots do not synchronize with later updates.

Reported statuses at import: 64 tasks, 3 Done, 3 In progress, 1 Blocked, and 57 Unreported. Setup work has not been used to infer additional completed tasks.
