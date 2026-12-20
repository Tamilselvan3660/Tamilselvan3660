# GitHub Profile Automation Guide

This setup is designed for a public profile repository named exactly `USERNAME/USERNAME`.
It automates maintenance and validation, not activity generation.

## Included automations

| Workflow | Trigger | What it does | Writes to default branch? |
|---|---|---|---|
| `profile-checks.yml` | Push, pull request, manual | Validates README local links, SVG XML, JavaScript/shell syntax, and common leaked-secret patterns | No |
| `profile-snake.yml` | Weekly, manual | Generates contribution-snake SVGs from the real GitHub contribution calendar and publishes them to `output` | No |
| `codeql.yml` | Push, weekly, manual | Runs CodeQL security analysis for JavaScript/TypeScript and GitHub Actions workflows | No |
| Dependabot | Weekly | Opens normal dependency-update pull requests for GitHub Actions | No automatic merge |

The `output` branch is reserved for generated SVG files. The workflow does not commit telemetry markers or synthetic contribution data to `main`.

## 1. Install the files

Copy the `.github/`, `scripts/`, and `docs/` folders from this package into the root of your profile repository. Do not overwrite files you already customized without reviewing the diff.

Your profile repository must be named exactly the same as your GitHub username, for example `yourname/yourname`.

## 2. Required GitHub settings

1. Open **Settings → Actions → General**.
2. Under Workflow permissions, choose **Read and write permissions** only if you want the snake workflow to publish to `output`. The workflow itself still declares its permissions explicitly; the repository setting must not block them.
3. Keep approval requirements enabled for workflows from outside collaborators.
4. Do not create a Personal Access Token for this setup. The workflows use the short-lived, repository-scoped `GITHUB_TOKEN`.
5. In **Settings → Code security and analysis**, enable code scanning if it is available for the repository. If CodeQL is unavailable or not needed, remove `codeql.yml`.

For additional protection, configure a ruleset for `main` to require the `Profile Quality Checks` status before merging. Do not require a PR for a solo repo unless you want that review process.

## 3. Lock GitHub Actions dependencies

The workflow files use specific release tags for readability. Lock them to verified commits before relying on the workflows:

```bash
gh auth login
gh extension install github/gh-actions-lock
gh actions-lock

git status --short
git diff -- .github/workflows .github/dependabot.yml
git add .github/workflows
git commit -m "ci: lock GitHub Actions dependencies"
```

Review the generated `.github/workflows/actions.lock` and all workflow edits before committing. Never edit `actions.lock` by hand. Re-run `gh actions-lock` after adding or changing an action. Dependabot can keep locked workflow dependencies updated once the workflows are onboarded.

## 4. Add the contribution animation to README.md

Replace `USERNAME` with your real GitHub username and add this snippet where you want the animation to appear:

```html
<picture>
  <source
    media="(prefers-color-scheme: dark)"
    srcset="https://raw.githubusercontent.com/USERNAME/USERNAME/output/github-snake-dark.svg"
  />
  <img
    alt="GitHub contribution activity animation"
    src="https://raw.githubusercontent.com/USERNAME/USERNAME/output/github-snake.svg"
  />
</picture>
```

Run **Actions → Refresh Real Contribution Snake → Run workflow** once. After the run succeeds, the `output` branch will contain both SVGs. The generated image reflects the contribution calendar returned by GitHub; it does not add commits, issues, pull requests, or stars.

## 5. Verify locally

From the root of your profile repository:

```bash
python3 scripts/check_profile.py
```

This script is a lightweight hygiene check. It does not replace GitHub secret scanning, CodeQL, or a proper review. It makes no network calls and does not modify files.

## Safety rules

- Never use a loop that creates empty commits or meaningless file edits to inflate a contribution calendar.
- Never create/merge throwaway PRs, Discussions, or accepted answers to gain badges.
- Never use a broad personal access token when the repository-scoped `GITHUB_TOKEN` is sufficient.
- Never run untrusted pull-request code with write permissions or secrets.
- Never commit fake contribution grids. If the contribution API fails, the snake workflow should fail rather than invent data.
- Review every Dependabot PR before merging; updates are not automatically merged.
