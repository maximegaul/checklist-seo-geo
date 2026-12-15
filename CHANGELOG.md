# Changelog

Changes to the plugin. Changes to the checklist itself (new checks, updated guides) are listed on [checklist-seo-geo.com/en/changelog](https://checklist-seo-geo.com/en/changelog): the skills read the checklist online, so they always use its latest version.

## 1.3.2 · 2026-12-15

- The checklist has 875 checks: 42 checks that duplicated another one were merged into it. Their old addresses redirect to the check that stays, so links and saved audits keep working.

## 1.3.1 · 2026-11-28

- The skills tell you when a newer version of the plugin is available: the checklist announces the latest version in the header of its Markdown pages, and `audit` and `fix` compare it with their own. Nothing is updated without you. See [Update](README.md#update).

## 1.3.0 · 2026-11-27

- Two new modules for `audit`: `media` (news sites and publishers: Discover, Google News, News sitemap, paywall, feeds, preferred sources) and `community` (forums, Q&A, comments: discussion markup, spam, indexing of threads and profiles, pagination).
- `audit` reads the steps that now sort the checks of each topic (`#### ` headings of `checklist.md`).
- The checklist has 917 checks in 49 topics: 20 new checks, including Speculation Rules, bfcache, Long Animation Frames, Consent Mode v2 and query fan-out.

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
