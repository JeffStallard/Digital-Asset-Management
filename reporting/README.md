# Documentation reporting

Doc-Engineering collects public GitHub metrics. Portfolio renders them in its Docusaurus dashboard.

## Data collection

The reporting workflow runs daily at 11:17 UTC, on qualifying merges to main, and on manual dispatch. It tests the collector before compiling data, then publishes metrics.json to the dedicated reporting-data branch. No generated data is committed to main or content, and no Portfolio deployment is triggered by a data refresh.

The public JSON feed contains a schema version, the latest observation, and up to 90 daily observations. GitHub's API supplies documentation file counts from the default branch, open and recently closed issues (excluding pull requests and permanent QA logs), issue age, open and recently merged pull requests, QA log acknowledgment status and latest QA run, and production publishing workflow status and success counts. Thirty-day counts use a rolling UTC window; historical observations begin with the first successful collection. A completed QA workflow is not proof of zero findings. The pipeline repository has no independent QA-review or publishing run, so those fields are null.

## Maintenance

Add future public projects to repositories.json alongside their documentation roots, QA review-log number, and workflow filenames. Test the changes with the normal content-to-main pull request process. The collector fails rather than publishing incomplete or private-repository data; Portfolio retains access to the previous successful observation and displays its timestamp.

Public feed: https://raw.githubusercontent.com/JeffStallard/Doc-Engineering/reporting-data/metrics.json

The dashboard refreshes this feed at page load. Site presentation changes still require a Portfolio pull request and production deployment.
