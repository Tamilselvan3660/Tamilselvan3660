# GitHub Profile Setup & Deployment Guide

This repository contains the complete **Tamilselvan3660** GitHub Profile (`README.md`), custom black-and-metallic-silver SVG/PNG assets, and the automated contribution snake workflow.

---

## 1. Repository Structure

```text
Tamilselvan3660/
├── README.md
├── assets/
│   ├── github-banner.png
│   ├── developer-logo.svg
│   ├── hero-typing.svg
│   ├── section-divider.svg
│   ├── footer-signature.svg
│   └── project-graphics/
│       ├── civiclens-ai.svg
│       ├── upskillx.svg
│       └── aicte-portal.svg
├── .github/
│   └── workflows/
│       └── snake.yml
└── docs/
    └── profile-setup.md
```

---

## 2. Publishing to Your Profile Repository

Your special profile repository on GitHub is **`https://github.com/Tamilselvan3660/Tamilselvan3660`** (branch: `main`).

### Option A — Using Git CLI

```bash
git clone https://github.com/Tamilselvan3660/Tamilselvan3660.git
# Copy the contents of this directory into the cloned Tamilselvan3660 folder
git add .
git commit -m "feat: launch obsidian and metallic silver developer profile"
git push origin main
```

### Option B — Using GitHub Web UI

1. Open `https://github.com/Tamilselvan3660/Tamilselvan3660`.
2. Click **Add file → Upload files** and drag in `README.md`, `assets/`, `.github/`, and `docs/`.
3. Commit directly to `main`.

---

## 3. Enabling the Contribution Snake Workflow

The snake animation in `README.md` reads from:
`https://raw.githubusercontent.com/Tamilselvan3660/Tamilselvan3660/output/github-contribution-grid-snake-dark.svg`

To generate the `output` branch on first setup:

1. Go to **Settings → Actions → General** in `Tamilselvan3660/Tamilselvan3660`.
2. Under **Workflow permissions**, select **Read and write permissions** and click **Save**.
3. Open the **Actions** tab, select **Generate Contribution Snake**, and click **Run workflow** (it also runs automatically on push to `main` and every 12 hours).
4. Wait ~30 seconds for the workflow to complete and create the `output` branch.

---

## 4. Personalization Checklist

- **LinkedIn URL:** In `README.md`, replace `https://www.linkedin.com` (appears twice: Hero and Footer) with your exact profile URL (e.g., `https://www.linkedin.com/in/your-handle`).
- **UpSkillX Repository:** Currently links to `https://github.com/Tamilselvan3660?tab=repositories` while private/in development. Update to the direct repository URL when made public.

---

## 5. Verification Checklist

- [ ] All local assets (`assets/*.png`, `assets/*.svg`, `assets/project-graphics/*.svg`) render cleanly on `https://github.com/Tamilselvan3660`.
- [ ] `Generate Contribution Snake` workflow succeeds and `output` branch exists.
- [ ] Analytics cards (`github-readme-stats`, `top-langs`, `streak-stats`, `github-profile-summary-cards`) load without errors.
- [ ] Profile reads cleanly on both desktop and GitHub Mobile app.

