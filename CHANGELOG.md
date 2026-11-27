# Changelog

Changes to the plugin. Changes to the checklist itself (new checks, updated guides) are listed on [checklist-seo-geo.com/en/changelog](https://checklist-seo-geo.com/en/changelog): the skills read the checklist online, so they always use its latest version.

## 1.2.1 · 2026-11-27

- **Security**: the skills no longer pre-approve every `curl` command (`Bash(curl *)`), which allowed any host and uploads. They download pages through `fetch.sh`, which only fetches HTTPS pages of checklist-seo-geo.com into `.seo-geo-*.md` files; every other command asks for approval.

## 1.2.0 · 2026-11-27

- **Follow-up audits**: when `SEO-GEO-AUDIT.md` already exists, `audit` reads the changelog of the checklist and only reviews what changed since that audit: new checks, updated guides, and the checks left open in the previous report. The report now records the date of the audit.
- The checklist has 897 checks: new check 12.18, top-down, bottom-up and cross internal linking.

## 1.1.0 · 2026-11-26

- Plugin manifests for **Codex** (`.codex-plugin/`) and **Cursor** (`.cursor-plugin/`), sharing the same two skills.

## 1.0.1 · 2026-11-26

- Listing details for plugin directories: icon, documentation, support and privacy policy URLs.

## 1.0.0 · 2026-11-26

- First version: `audit` audits and fixes a project with the 896 checks of checklist-seo-geo.com and writes `SEO-GEO-AUDIT.md`; `fix` applies one check following its guide for the project's stack.
