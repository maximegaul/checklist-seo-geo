---
name: fix
description: Apply one check of the open SEO & GEO checklist of checklist-seo-geo.com to the current project, following its practical guide for the project's stack (server, CDN, CMS or framework). Use when the user names a check by number (06.03), title, keyword or guide URL and wants it implemented or verified.
argument-hint: "<check number, keyword or guide URL> [lang: en|fr|es|de]"
allowed-tools: Bash(${CLAUDE_SKILL_DIR}/fetch.sh *)
---

# Apply one check of checklist-seo-geo.com

You implement one check of the open SEO & GEO checklist published at https://checklist-seo-geo.com in the project of the current folder, following its guide.

Arguments: $ARGUMENTS

Download pages of checklist-seo-geo.com only with the `fetch.sh` script of this skill: `${CLAUDE_SKILL_DIR}/fetch.sh <path> <.seo-geo-name.md>`, written exactly like that, without quotes around the script path, and with quotes around a path that contains `?` or `&`. It only reaches checklist-seo-geo.com and only writes `.seo-geo-*.md` files in the current folder, so it runs without asking. In an agent that does not set `CLAUDE_SKILL_DIR`, use the `fetch.sh` file next to this `SKILL.md`. Any other `curl`, for example on the user's live site, asks for the user's approval.

## 1. Find the check

- **Language** of the guide: `en`, `fr`, `es` or `de`. Use the one given in the arguments, otherwise the user's language when it is one of these, otherwise `en`. Answer in the user's language.
- A **guide URL** (https://checklist-seo-geo.com/…): use it directly.
- A **check number** (`06.03`) or **keywords** (`brotli`, `canonical`, `hreflang`): download the checklist and search it.

```bash
${CLAUDE_SKILL_DIR}/fetch.sh /{lang}/checklist.md .seo-geo-checklist.md
grep -n "\*\*06.03\*\*" .seo-geo-checklist.md
grep -in "brotli" .seo-geo-checklist.md
```

Each check is one line: `- [ ] **06.03** [Title](guide URL) — summary. [Markdown](guide URL.md)`. Several matches: show them and ask the user which one. Delete `.seo-geo-checklist.md` afterwards.

## 2. Read the guide

Download the guide in Markdown (its URL followed by `.md`):

```bash
${CLAUDE_SKILL_DIR}/fetch.sh {guide URL}.md .seo-geo-guide.md
```

Its sections: « In short », « Why it matters », « What it improves », « How to check », « How to implement » (one `###` subsection per environment: Apache, Nginx, Cloudflare, WordPress, Laravel, Next.js…, with « Versions » lines), « Common mistakes », FAQ and resources. Read the headings first, then only the sections you need. Delete the file afterwards.

## 3. Check, then implement

1. Identify the stack from the repository (framework or CMS, web server, CDN, host).
2. Run « How to check » on the project, and on the live site with curl when the check depends on the production server. If the project is already compliant, say so and stop.
3. Apply the subsection of « How to implement » for the stack, adapted to the versions in use. Keep the changes minimal and in the project's own conventions.
4. Go through « Common mistakes » and make sure the change avoids them.
5. Show the diff, explain what changed and what the user still has to do outside the code (Search Console, DNS, hosting panel, CDN dashboard), with the link to the guide.

Never deploy, restart a service or change production settings without the user's explicit approval.

## 4. Plugin update

This skill is version 1.3.1 of the checklist-seo-geo plugin. The header of `.seo-geo-checklist.md` and of every guide has a line `- Plugin checklist-seo-geo: <version> · <URL>` with the latest published version:

```bash
grep -h -m1 "^- Plugin checklist-seo-geo:" .seo-geo-guide.md
```

Read it before deleting the file. If that version is higher than 1.3.1, add one last line to your answer: a newer version of the plugin is available, with the link https://github.com/maximegaul/checklist-seo-geo#update. Never update the plugin yourself, and say nothing when the line is missing or the version is the same.
