# Pipeline

![Pipeline](pipeline.png)

The Documentation Engineering repository independently builds and publishes the [Documentation Engineering Repository Explorer](https://jeffstallard.github.io/Doc-Engineering/). The [professional portfolio](https://jeffstallard.github.io/Portfolio/) is maintained and published by the separate [Portfolio repository](https://github.com/JeffStallard/Portfolio). Updating Documentation Engineering does not redeploy the portfolio. Follow the [Portfolio publishing pipeline](https://github.com/JeffStallard/Portfolio/blob/main/Documentation/Pipeline.md) when featured project descriptions, writing samples, the blog or other website content changes.

## Shared pipeline

This project follows the [shared documentation lifecycle and editorial governance](https://github.com/JeffStallard/Documentation-Pipeline/blob/c68525694a14ed3f816f7d90d39385ee4cd829f6/Documentation/Lifecycle.md). Its QA workflow calls the reusable workflow in that repository at an immutable commit SHA. Project-specific scan paths, editorial and Markdown configuration, QA review issue, publishing workflow, and branch governance remain local.

To upgrade the common QA implementation, update the pinned SHA in `.github/workflows/documentation-qa.yml` on `content`. Review the resulting reports and the project build before merging. The project-specific process below supplements the shared baseline.

## Table of Contents

- [Branches](#branches)
- [Publishing Lifecycle](#publishing-lifecycle)
  - [Stage 1 - Planning](#stage-1---planning)
  - [Stage 2 - Authoring](#stage-2---authoring)
  - [Stage 3 - Review automated QA findings](#stage-3---review-automated-qa-findings)
    - [Review and acknowledge the permanent QA log](#review-and-acknowledge-the-permanent-qa-log)
    - [Locate workflow summaries and downloadable reports](#locate-workflow-summaries-and-downloadable-reports)
  - [Stage 4 - Create a pull request](#stage-4---create-a-pull-request)
  - [Stage 5 - Review and validate](#stage-5---review-and-validate)
    - [Troubleshooting failed builds and reviewing QA reports](#troubleshooting-failed-builds-and-reviewing-qa-reports)
  - [Stage 6 - Merge and publish](#stage-6---merge-and-publish)
    - [Automated publication](#automated-publication)
  - [Stage 7 - Verify production](#stage-7---verify-production)
  - [Stage 8 - Maintain the content branch](#stage-8---maintain-the-content-branch)
- [Administration and Governance](#administration-and-governance)
  - [Protect the production branch](#protect-the-production-branch)
  - [Maintain pipeline documentation](#maintain-pipeline-documentation)
  - [Content governance](#content-governance)
- [Terminology](#terminology)

## Branches

- **`main` - Production.** Contains approved content and the source for your published website.
- **`content` - Development and staging.** Contains new project content, revised documentation, Explorer changes, and other changes being prepared for publication.

The important distinction is that committing content and publishing content become two separate activities. I can commit changes to the `content` branch as often as I want without affecting my production website.

## Publishing Lifecycle

### Stage 1 - Planning

Create a GitHub Issue to track the change, and manage it through your existing project board.

If no project board is available, track the work using GitHub Issues.

### Stage 2 - Authoring

Switch to the `content` branch before editing or uploading any files.

Make your project changes and commit them to `content`. Refine and recommit as necessary.

### Stage 3 - Review automated QA findings

QA scans project documentation under `Documentation/`. The Documentation Quality Assurance workflow runs automatically when you commit to `content` and when you create or update a pull request targeting `main`. Review the results before merging, even if the workflow succeeds. QA findings are advisory.

#### Review and acknowledge the permanent QA log

1. Open [Documentation QA - Review Log (issue #97)](https://github.com/JeffStallard/Doc-Engineering/issues/97). Subscribe to the issue to receive GitHub notifications.
2. After committing to `content`, wait for the QA workflow to consolidate the reports and complete the **Append report to permanent QA review issue** job.
3. Automation appends the full consolidated report as a new comment (or multiple comments for a large report), identifies the revision and workflow run, and reopens the issue if closed.
4. Review all outstanding reports, correct relevant findings on `content`, and review subsequent reports. Optionally record editorial decisions in an issue comment.
5. Manually close issue #97 to acknowledge the outstanding reports. The next eligible QA run reopens it. Closure is a manual review checkpoint, not an enforced merge requirement.

Previous reports remain in the issue after downloadable artifacts expire. Same-repository pull requests targeting `main` also generate review-log entries; external fork pull requests do not. Reports are public.

#### Locate workflow summaries and downloadable reports

1. Open the repository's [Actions tab](https://github.com/JeffStallard/Doc-Engineering/actions).
2. In the left sidebar under **All workflows**, select [Documentation Quality Assurance](https://github.com/JeffStallard/Doc-Engineering/actions/workflows/documentation-qa.yml).
3. Select the run corresponding to your commit or pull request revision. Check the branch, commit identifier, and run date.
4. Wait for **Consolidate QA reports** and **Append report to permanent QA review issue** to complete (the latter is skipped for external fork pull requests). If posting fails, inspect that job's logs.
5. Select **Summary** in the individual run's left sidebar, above the jobs list, and scroll down to review the consolidated findings.
6. Under **Artifacts**, select **documentation-qa-report** and extract `documentation-qa.md` from the downloaded ZIP file. Individual reports are also available. Artifacts are retained for 30 days.

### Stage 4 - Create a pull request

1. Select **Pull requests**.
2. Click **New pull request**.
3. Configure the branches as follows:
   - **Base:** `main`
   - **Compare:** `content`
4. Click **Create pull request**.
5. Enter a descriptive title and explain what the changes accomplish.

If the content isn't ready for final review, you can create a draft pull request instead. A pull request allows you to review the proposed changes before incorporating them into production.

[GitHub Docs - Pull Request Quickstart](https://docs.github.com/en/pull-requests/get-started/pull-request-quickstart)

### Stage 5 - Review and validate

The Documentation Quality Assurance workflow runs on commits to `content` and pull requests targeting `main`. Vale checks editorial style using Microsoft rules; Lychee checks external HTTP/HTTPS links; Markdownlint checks Markdown conventions. These checks are advisory. Review their logs and correct findings as appropriate. Explorer build validation runs on pull requests and must succeed for deployment. Review the following before publishing:

- Technical and factual accuracy
- Grammar, spelling, and clarity
- Markdown and MDX formatting
- Hyperlink functionality
- Content organization and navigation
- Image and PDF accessibility
- Copyright and confidentiality
- Successful Explorer build

> [!NOTE]
> A successful build establishes that the website can be generated. It does not guarantee that the content is accurate or that every external link works.

#### Troubleshooting failed builds and reviewing QA reports

If a pull request build fails, do not merge until the cause has been corrected and a new build passes.

1. Open the pull request's **Checks** tab, or open the repository's **Actions** tab and select the failed **Build and publish Documentation Engineering Explorer** run.
2. Open the failed job and expand the failed step. Read the actual error message rather than relying on the final exit code.
3. Open [Documentation Quality Assurance](https://github.com/JeffStallard/Doc-Engineering/actions/workflows/documentation-qa.yml), select the run for the same pull request and revision, and wait for the **Consolidate QA reports** job to complete. See [Stage 3 - Review automated QA findings](#stage-3---review-automated-qa-findings) for detailed navigation.
4. In the individual run, select **Summary** in the left sidebar above the jobs list, then consult the consolidated Vale, Lychee, and Markdownlint findings. Alternatively, scroll to **Artifacts** and download `documentation-qa-report.zip`, which contains `documentation-qa.md`. Individual reports remain available for troubleshooting. Reports are retained for 30 days.
5. Correlate relevant findings with the build error. QA reports are advisory and do not replace the Explorer build logs; a successful QA workflow does not establish that the website builds successfully. If a report is unavailable, inspect the corresponding QA job logs.
6. Correct the source on `content`, commit the changes, and review the new QA reports and build results before merging.

Review the consolidated report even when the build passes, since advisory findings do not necessarily block publication. Review the latest pull request report in [issue #97](https://github.com/JeffStallard/Doc-Engineering/issues/97) and close the issue to acknowledge outstanding reports before merging.

### Stage 6 - Merge and publish

Once you're satisfied:

1. Open the pull request.
2. Verify that the automated build passed.
3. Click **Merge pull request**.
4. Confirm the merge.
5. Monitor GitHub Actions.
6. Proceed to Stage 7 after successful deployment.

> [!IMPORTANT]
> Use the standard **Create a merge commit** option.
> **DO NOT** delete your `content` branch after merging.

#### Automated publication

After a merge to `main`, the publishing workflow validates JavaScript, assembles the Repository Explorer, generates legacy PDF thumbnails and redirects, and writes HTML and XML site maps. It deploys the Documentation Engineering Explorer independently to GitHub Pages. Former portfolio routes under the new Doc-Engineering Pages address redirect to the Portfolio website. The previous Digital-Asset-Management Pages address is not automatically redirected by GitHub. Sample and resume compatibility copies remain available at the new address. The live portfolio is not rebuilt.

### Stage 7 - Verify production

After successful deployment, visually inspect the Documentation Engineering Explorer, including navigation, PDF thumbnails, and the HTML and XML site maps. There is no hosted staging preview. If corrections are needed, make them on `content` and repeat the publishing cycle. Close the associated issue after verification.

### Stage 8 - Maintain the content branch

The `content` branch is intended to be permanent.

Before starting a new publishing cycle, ensure that it includes any changes made to `main` since your last merge.

If it falls behind, merge `main` back into `content`. You can do this using GitHub Desktop or a reverse pull request with `content` as the base and `main` as the compare branch.

Also, disable automatic deletion of head branches under your repository's pull request settings if that option is enabled.

> [!WARNING]
> Your repository is public, so unpublished content committed to `content` is still publicly accessible through GitHub. It simply won't appear on the published Explorer. Never use the branch to store confidential material.

## Administration and Governance

### Protect the production branch

Once you've successfully tested the workflow, configure branch protection so you don't accidentally bypass your publishing process.

1. Navigate to **Repository > Settings > Rules > Rulesets > New branch ruleset**.
2. Configure the following settings:

   | Setting | Value |
   | --- | --- |
   | Ruleset name | Production Content Governance |
   | Enforcement status | Active |
   | Target branch | `main` |
   | Require a pull request before merging | Enabled |
   | Required approving reviews | 0 |
   | Require status checks to pass | Enabled |
   | Required status check | `build` (select the actual check after it has run) |
   | Block force pushes | Enabled |
   | Restrict deletions | Enabled |

3. Configure these rules after your first successful test pull request so that the required build check is available for selection.

### Maintain pipeline documentation

Maintain this document (`Documentation/Pipeline.md`) as the publishing process evolves. Make revisions on `content` and publish them through the same pull request process.

### Content governance

| Governance area | Documented process |
| --- | --- |
| Content planning | Issues and project board |
| Authoring | Markdown and MDX |
| Version control | Git branch and commit strategy |
| Quality assurance | Manual review, Vale, Lychee, Markdownlint, Explorer build validation, and permanent QA review log (issue #97) |
| Change approval | Pull requests |
| Publication | GitHub Actions and GitHub Pages; Documentation Engineering Explorer, archived PDF thumbnails, redirects, and generated site maps |
| Maintenance | Revisions, corrections, and retirement |
| Traceability | Issues, commits, pull request history, and persistent QA reports and acknowledgment history |

This is particularly relevant to your job search because it gives you a working demonstration of **end-to-end content lifecycle management, documentation governance, docs-as-code, and automated publishing** rather than simply listing those skills on your resume.

## Terminology

To keep myself straight, these are the concepts I'll be working with:

- **Repository** - The collection of files and their version history.
- **Branch** - An independent line of development within a repository.
- **Commit** - A recorded set of changes to one or more files.
- **Push** - Transfer local commits to GitHub.
- **Pull** - Retrieve and integrate changes from GitHub into your local repository.
- **Pull Request (PR)** - A formal proposal to incorporate changes from one branch into another.
- **Merge** - Incorporate changes from one branch into another.
- **Build** - Validate and assemble Explorer source files into a functional website.
- **Deployment** - Publish the generated website.
- **CI** - Continuous Integration: automatically validating changes.
- **CD** - Continuous Delivery or Deployment: preparing or publishing validated changes.
