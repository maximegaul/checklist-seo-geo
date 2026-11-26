# checklist-seo-geo for Claude Code

Audit and fix your project with the open SEO & GEO checklist of [checklist-seo-geo.com](https://checklist-seo-geo.com): 896 checks in 47 topics, from crawling and Core Web Vitals to structured data and visibility in AI assistants. Each check has a practical guide with one section per stack (Apache, Nginx, Cloudflare, WordPress, Shopify, Laravel, Next.js…).

The plugin reads the Markdown versions of the checklist and of its guides: nothing to configure, no account, no API key.

## Install

```
/plugin marketplace add maximegaul/checklist-seo-geo
/plugin install checklist-seo-geo@checklist-seo-geo
```

## Skills

### `/checklist-seo-geo:audit [site URL] [lang] [all]`

Audits the project in the current folder:

1. identifies the stack and the type of site (local business, e-commerce, SaaS, international, migration);
2. downloads the checklist filtered for this site, critical and important checks first (`all` for every priority);
3. classifies each check: OK, to fix in the code, outside the code (Search Console, DNS, content…), not applicable;
4. fixes what can be fixed, one commit per check on a separate branch, following each guide;
5. writes `SEO-GEO-AUDIT.md` with the status of every check and the link to its guide.

```
/checklist-seo-geo:audit https://example.com
/checklist-seo-geo:audit https://example.com fr all
```

### `/checklist-seo-geo:fix <check> [lang]`

Applies one check, found by number, keywords or guide URL, following the section of its guide for your stack:

```
/checklist-seo-geo:fix 06.03
/checklist-seo-geo:fix brotli
/checklist-seo-geo:fix https://checklist-seo-geo.com/en/performance-core-web-vitals/enable-brotli-gzip
```

Claude also uses these skills on its own when you ask for an SEO or GEO audit.

## Languages

The checklist exists in English (`en`), French (`fr`), Spanish (`es`) and German (`de`). The skills pick your language when it is one of these, otherwise English.

## Safety

The skills only download public pages of checklist-seo-geo.com with `curl`. They never deploy, restart a service or change production settings without your approval, and show the diff before sensitive changes.

## Licence

Plugin: MIT. Checklist and guides: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), credit « Checklist SEO & GEO » with a link to the source page.
