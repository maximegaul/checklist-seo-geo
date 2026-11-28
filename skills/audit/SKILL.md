---
name: audit
description: Audit the current project against the open SEO & GEO checklist of checklist-seo-geo.com (917 checks, one practical guide per check), fix what can be fixed in the code and write SEO-GEO-AUDIT.md. Use when the user asks for an SEO, GEO, AI search or technical SEO audit of their codebase or website.
argument-hint: "[site URL] [lang: en|fr|es|de] [all]"
allowed-tools: Bash(${CLAUDE_SKILL_DIR}/fetch.sh *)
---

# SEO & GEO audit with checklist-seo-geo.com

You audit the project in the current folder with the open SEO & GEO checklist published at https://checklist-seo-geo.com, then fix what can be fixed in the code. Every check has a guide that says why it matters, how to verify it and how to implement it on each server, CDN, CMS and framework: follow the guides rather than your own habits.

Arguments: $ARGUMENTS

Download pages of checklist-seo-geo.com only with the `fetch.sh` script of this skill: `${CLAUDE_SKILL_DIR}/fetch.sh <path> <.seo-geo-name.md>`, written exactly like that, without quotes around the script path, and with quotes around a path that contains `?` or `&`. It only reaches checklist-seo-geo.com and only writes `.seo-geo-*.md` files in the current folder, so it runs without asking. In an agent that does not set `CLAUDE_SKILL_DIR`, use the `fetch.sh` file next to this `SKILL.md`. Any other `curl`, for example on the user's live site, asks for the user's approval.

## 1. Settings

- **Language** of the checklist: `en`, `fr`, `es` or `de`. Use the one given in the arguments, otherwise the user's language when it is one of these, otherwise `en`. Write the report in the user's language.
- **Site address**: the URL given in the arguments, otherwise find the production address in the project (configuration, environment files, deployment settings). Ask the user if you cannot find it. Without an address, skip the live checks.
- **Scope**: critical and important checks (`P0,P1`) by default; all priorities when the arguments contain `all`.
- **Previous audit**: if `SEO-GEO-AUDIT.md` already exists at the root of the project, this is a follow-up audit: see step 3b.

## 2. Understand the project

Identify from the repository:

- The **stack**: framework or CMS, web server, CDN and host (for example Laravel on Nginx behind Cloudflare). The guides have one section per environment: Apache, Nginx, LiteSpeed, Caddy, IIS, Cloudflare, AWS, Google Cloud, Azure, Fastly, Varnish, Plesk, cPanel, Vercel, Netlify, WordPress, Shopify, PrestaShop, Magento, Drupal, Joomla, Wix, Squarespace, Webflow, Laravel, Symfony, Next.js, Nuxt, Astro, and shared hosting.
- The **modules** that apply to the site: `local` (local business), `ecommerce`, `saas`, `international` (several languages or countries), `migration` (redesign or domain change in progress), `media` (news site or publisher: Discover, Google News), `community` (forum, Q&A, comments or other user-generated content). Topics of other modules are left out.

## 3. Get the checklist

Download the filtered checklist once, with `fetch.sh` rather than a web fetch tool (it is a large Markdown file, 150 to 350 KB):

```bash
${CLAUDE_SKILL_DIR}/fetch.sh "/{lang}/checklist.md?priorities=P0,P1&modules={modules}" .seo-geo-checklist.md
```

- `modules`: comma-separated list of the modules that apply; leave it empty (`modules=`) when none applies.
- `priorities`: `P0,P1` by default, `P0,P1,P2,P3` with `all`.

Do not load the whole file at once. Read it topic by topic (`### ` headings) with grep or sed; inside a topic, `#### ` headings sort the checks into steps, in working order. Each check is one line: `- [ ] **06.03** [Title](guide URL) — summary. [Markdown](guide URL.md)`.

Delete `.seo-geo-checklist.md` at the end, or add it to `.gitignore`.

## 3b. Follow-up audit: only what changed

When `SEO-GEO-AUDIT.md` exists, read the date of that audit in its settings, then download the changelog of the checklist:

```bash
${CLAUDE_SKILL_DIR}/fetch.sh /{lang}/{changelog}.md .seo-geo-changelog.md
```

`{changelog}` is `changelog` in English, `nouveautes` in French, `novedades` in Spanish, `neuigkeiten` in German. Dates are `YYYY-MM-DD`. Then limit the audit to:

- the checks listed in the announcements dated after the previous audit (new or changed checks);
- the guides updated after the previous audit, in « Updated guides » (re-read them: the recommended implementation may have changed);
- the checks the previous report left as « Code » and not done, or as « Outside the code ».

When a date after the previous audit is marked as a general revision, or the user asks for it, run the full audit instead. Update `SEO-GEO-AUDIT.md` rather than rewriting it, and delete `.seo-geo-changelog.md` at the end.

## 4. Classify every check

Inspect the repository (server configuration, templates, routes, robots.txt, sitemaps, HTTP headers, metadata, structured data, redirects, rendering) and give each check one status:

- **OK**: already compliant;
- **Code**: to fix in the code;
- **Outside the code**: Search Console, DNS, hosting panel, content, third-party tools;
- **Not applicable**: with the reason.

When a check depends on the production server and you have the site address, test the live site with curl (HTTP headers, redirects, robots.txt, sitemap, status codes).

## 5. Fix

- Work by priority: critical first, then important.
- Before fixing a check, read its guide in Markdown (the guide URL followed by `.md`): « How to check », then the section of « How to implement » for the stack. Download it with `fetch.sh` (`.seo-geo-guide.md`) when it is long.
- Work on a separate branch, one commit per check, and show the user the diff before applying anything sensitive.
- Never deploy, restart a service or change production settings without the user's explicit approval.
- Never break what works: one canonical URL per page, no accidental `noindex`, a 301 redirect for every moved URL.

## 6. Report

Finish with `SEO-GEO-AUDIT.md` at the root of the project:

- the date of the audit (`YYYY-MM-DD`) and the settings used (language, site, stack, modules, priorities);
- a table per topic: check number, title linked to its guide, status, what you did, what is left for the user;
- the list of actions outside the code, each with the link to its guide.

The content of checklist-seo-geo.com is under CC BY 4.0: keep the links to the guides in the report.

Then, if the user wants to go further, run the complementary and experimental checks (`priorities=P2,P3`) the same way.

## 7. Plugin update

This skill is version 1.3.1 of the checklist-seo-geo plugin. The header of `.seo-geo-checklist.md` has a line `- Plugin checklist-seo-geo: <version> · <URL>` with the latest published version:

```bash
grep -h -m1 "^- Plugin checklist-seo-geo:" .seo-geo-checklist.md
```

Read it before deleting the file. If that version is higher than 1.3.1, add one last line to your answer: a newer version of the plugin is available, with the link https://github.com/maximegaul/checklist-seo-geo#update. Never update the plugin yourself, and say nothing when the line is missing or the version is the same.
