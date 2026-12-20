# NEXUS ELITE — Setup & Automation Guide

## 1. File Structure

```text
Tamilselvan3660/
├── README.md
├── assets/
│   ├── nexus-hero.svg
│   ├── nexus-terminal.svg
│   ├── nexus-divider.svg
│   ├── nexus-tech-stack.svg
│   ├── nexus-live-stats.svg
│   ├── nexus-footer.svg
│   ├── project-findora.svg
│   ├── project-drift.svg
│   ├── project-civiclens.svg
│   └── project-cinema.svg
├── scripts/
│   └── generate_nexus_stats.py
├── .github/
│   └── workflows/
│       └── nexus-stats.yml
└── docs/
    └── NEXUS_SETUP.md
```

## 2. Live Stats Automation (`.github/workflows/nexus-stats.yml`)

- `scripts/generate_nexus_stats.py` queries the public GitHub API for `Tamilselvan3660` and regenerates `assets/nexus-live-stats.svg` with real repository, star, fork, follower, and primary language counts.
- To enable weekly automated updates on GitHub Actions:
  1. Ensure `.github/workflows/nexus-stats.yml` is committed to `main` (run `gh auth refresh -s workflow` or upload via GitHub Web UI).
  2. In **Settings → Actions → General**, set **Workflow permissions** to **Read and write permissions**.

## 3. Profile Links

- Replace `https://www.linkedin.com` and `https://www.credly.com` in `README.md` with your exact profile URLs.
