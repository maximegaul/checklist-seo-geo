<p align="center">
  <a href="https://checklist-seo-geo.com"><img src="assets/banner.svg" alt="checklist-seo-geo: a Claude Code plugin that audits and fixes your project with 917 SEO and GEO checks" width="100%"></a>
</p>

<p align="center">
  <a href="https://checklist-seo-geo.com"><img src="https://img.shields.io/badge/checklist--seo--geo.com-917_checks-c6f432?labelColor=0b0c0e&style=flat-square" alt="917 checks"></a>
  <img src="https://img.shields.io/badge/plugin-Claude_Code_·_Codex_·_Grok_Build-c6f432?labelColor=0b0c0e&style=flat-square" alt="Plugin for Claude Code, Codex and Grok Build (formerly Cursor)">
  <img src="https://img.shields.io/badge/languages-en_·_fr_·_es_·_de-eceef1?labelColor=0b0c0e&style=flat-square" alt="Languages: English, French, Spanish, German">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-eceef1?labelColor=0b0c0e&style=flat-square" alt="MIT licence"></a>
</p>

<p align="center">
  <b>Audit and fix any codebase with the open SEO &amp; GEO checklist of <a href="https://checklist-seo-geo.com">checklist-seo-geo.com</a>.</b><br>
  Crawling, indexing, Core Web Vitals, structured data, international SEO and visibility in AI assistants:<br>
  every check comes with a practical guide, written for your stack.
</p>

---

## Install

### Claude Code

Run these two commands one after the other (not pasted together):

```
/plugin marketplace add maximegaul/checklist-seo-geo
```

```
/plugin install checklist-seo-geo@checklist-seo-geo
```

### Codex

```
codex plugin marketplace add maximegaul/checklist-seo-geo
```

Then install **checklist-seo-geo** from the plugins list. The skills answer to `$audit` and `$fix`, or start on their own when you ask for an SEO or GEO audit.

### Grok Build (formerly Cursor)

Cursor was renamed Grok Build on 30 November 2026; folders and manifests keep their `cursor` names. The plugin manifest is in `.cursor-plugin/`. A team admin can import this repository in the dashboard (Plugins › Add Marketplace › Import from Repo). For a single project, copy the `skills/` folder into `.cursor/skills/`. The skills show up when you type `/` in the Agent chat, or start on their own.

### Any other agent

`skills/audit/SKILL.md` and `skills/fix/SKILL.md` follow the open [Agent Skills](https://agentskills.io) format: copy them into the skills folder of your agent.

No account, no API key, nothing to configure: the skills read the public Markdown versions of the checklist and of its guides.

## Update

The skills tell you when a newer version of the plugin is out: the checklist announces the latest version and they compare it with their own.

- **Claude Code**: `claude plugin marketplace update checklist-seo-geo`, then `claude plugin update checklist-seo-geo@checklist-seo-geo`, and restart Claude Code. You can also turn on auto-update for this marketplace in `/plugin` › Marketplaces.
- **Codex**: refresh the marketplace, then update the plugin from the plugins list.
- **Grok Build (formerly Cursor) and other agents**: copy the `skills/` folder again from this repository.

What changed in each version: [CHANGELOG.md](CHANGELOG.md) and the [releases](https://github.com/maximegaul/checklist-seo-geo/releases).

## Two skills

| Command | What it does |
| --- | --- |
| `/checklist-seo-geo:audit [site] [lang] [all]` | Audits the whole project, critical and important checks first, fixes what the code can fix and writes `SEO-GEO-AUDIT.md`. |
| `/checklist-seo-geo:fix <check> [lang]` | Applies one check, found by number, keywords or guide URL, following the section of its guide for your stack. |

```
/checklist-seo-geo:audit https://example.com
/checklist-seo-geo:audit https://example.com fr all
/checklist-seo-geo:fix 06.08
/checklist-seo-geo:fix hreflang
/checklist-seo-geo:fix https://checklist-seo-geo.com/en/performance-core-web-vitals/enable-brotli-gzip
```

Run `audit` again later: when `SEO-GEO-AUDIT.md` is already there, it only reviews what changed in the checklist since that audit (new checks, updated guides) and what the previous report left open.

In Claude Code, the skills are `/checklist-seo-geo:audit` and `/checklist-seo-geo:fix`; in Codex, `$audit` and `$fix`. Every agent also reaches for them on its own when you ask for an SEO or GEO audit.

<p align="center">
  <img src="assets/how-it-works.svg" alt="How it works: reads your project, fetches the checklist, fixes the code, writes the report" width="100%">
</p>

## What it checks

<p align="center">
  <img src="assets/checklist.svg" alt="917 checks in 49 topics: SEO 341, GEO 194, International 162, Management 136, Industry modules 84. By priority: 348 critical, 510 important, 32 complementary, 27 experimental." width="100%">
</p>

The audit adapts the checklist to the project:

- **Stack**: one section per environment in every guide: Apache, Nginx, LiteSpeed, Caddy, IIS, Cloudflare, AWS, Google Cloud, Azure, Fastly, Varnish, Plesk, cPanel, Vercel, Netlify, WordPress, Shopify, PrestaShop, Magento, Drupal, Joomla, Wix, Squarespace, Webflow, Laravel, Symfony, Next.js, Nuxt, Astro and shared hosting.
- **Type of site**: the local business, e-commerce, SaaS, international and migration topics are kept only when they apply.
- **Priority**: critical and important checks by default, every check with `all`.

## The report

Each check ends up with a status, and the report links to its guide:

| Status | Meaning |
| --- | --- |
| ✅ OK | Already compliant. |
| 🛠️ Code | Fixed in the code, one commit per check on a separate branch. |
| 📋 Outside the code | Left for you: Search Console, DNS, hosting panel, content, third-party tools. |
| ➖ Not applicable | With the reason. |

## Safety

- The skills download public pages of checklist-seo-geo.com with a small script, `fetch.sh` (HTTPS GET only, that host only, output limited to `.seo-geo-*.md` files in the project folder). It is the only command they may run without asking; any other command, such as `curl` on your live site, asks for your approval.
- They work on a separate branch and show the diff before sensitive changes.
- They never deploy, restart a service or change production settings without your approval.

## Languages

The checklist and its guides exist in English, French, Spanish and German. The skills use your language when it is one of these, otherwise English.

## Without Claude Code

Every page of [checklist-seo-geo.com](https://checklist-seo-geo.com) builds a ready-made prompt for Grok Build (formerly Cursor), GitHub Copilot, ChatGPT or Claude, and the whole checklist is available in Markdown for any tool: [`/en/checklist.md`](https://checklist-seo-geo.com/en/checklist.md).

## Changelog

Plugin versions: [CHANGELOG.md](CHANGELOG.md). Checklist updates: [checklist-seo-geo.com/en/changelog](https://checklist-seo-geo.com/en/changelog).

## Licence

Plugin: [MIT](LICENSE). Checklist and guides: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), credit « Checklist SEO & GEO » with a link to the source page.
