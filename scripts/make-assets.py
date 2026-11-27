import os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
BG, PANEL, LINE, TEXT, MUTED, LIME, INK = '#0b0c0e', '#141619', '#25282e', '#eceef1', '#8b9099', '#c6f432', '#0d0e10'
SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Liberation Mono', monospace"

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def head(w, h, title):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}">
<title>{esc(title)}</title>
<defs>
  <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="#ffffff" stroke-opacity="0.045"/></pattern>
  <radialGradient id="glow" cx="100%" cy="0%" r="70%"><stop offset="0" stop-color="{LIME}" stop-opacity="0.22"/><stop offset="1" stop-color="{LIME}" stop-opacity="0"/></radialGradient>
  <radialGradient id="glow2" cx="0%" cy="100%" r="60%"><stop offset="0" stop-color="{LIME}" stop-opacity="0.08"/><stop offset="1" stop-color="{LIME}" stop-opacity="0"/></radialGradient>
</defs>
<rect width="{w}" height="{h}" rx="24" fill="{BG}"/>
<rect width="{w}" height="{h}" rx="24" fill="url(#grid)"/>
<rect width="{w}" height="{h}" rx="24" fill="url(#glow)"/>
<rect width="{w}" height="{h}" rx="24" fill="url(#glow2)"/>
<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="23.5" fill="none" stroke="{LINE}"/>
'''

def logo(x, y, s=40):
    k = s / 32
    return f'''<g transform="translate({x} {y}) scale({k})"><rect width="32" height="32" rx="7" fill="{LIME}"/><path d="M8.5 16.8l4.8 4.8L23.5 11" fill="none" stroke="{INK}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/></g>'''

def terminal(x, y, w, h, title, lines):
    out = [f'<g transform="translate({x} {y})">',
           f'<rect width="{w}" height="{h}" rx="14" fill="{PANEL}" stroke="{LINE}"/>',
           f'<path d="M0 14a14 14 0 0 1 14-14h{w-28}a14 14 0 0 1 14 14v26H0z" fill="#1b1e22"/>',
           f'<line x1="0" y1="40" x2="{w}" y2="40" stroke="{LINE}"/>']
    for i, c in enumerate(['#ff5f57', '#febc2e', '#28c840']):
        out.append(f'<circle cx="{22 + i * 20}" cy="20" r="6" fill="{c}" opacity="0.85"/>')
    out.append(f'<text x="{w/2}" y="25" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{MUTED}">{esc(title)}</text>')
    ly = 72
    for kind, text in lines:
        if kind == 'gap':
            ly += 12
            continue
        if kind == 'cmd':
            out.append(f'<text x="22" y="{ly}" font-family="{MONO}" font-size="15"><tspan fill="{LIME}">&gt; </tspan><tspan fill="{TEXT}">{esc(text)}</tspan></text>')
        elif kind == 'ok':
            out.append(f'<text x="22" y="{ly}" font-family="{MONO}" font-size="14"><tspan fill="{LIME}">✓ </tspan><tspan fill="{TEXT}">{esc(text)}</tspan></text>')
        elif kind == 'fix':
            out.append(f'<text x="22" y="{ly}" font-family="{MONO}" font-size="14"><tspan fill="#ffb454">● </tspan><tspan fill="{TEXT}">{esc(text)}</tspan></text>')
        elif kind == 'out':
            out.append(f'<text x="22" y="{ly}" font-family="{MONO}" font-size="14"><tspan fill="#7cc4ff">◆ </tspan><tspan fill="{TEXT}">{esc(text)}</tspan></text>')
        elif kind == 'legend':
            out.append(f'<text x="22" y="{ly}" font-family="{MONO}" font-size="13"><tspan fill="{LIME}">✓</tspan><tspan fill="{MUTED}"> compliant   </tspan><tspan fill="#ffb454">●</tspan><tspan fill="{MUTED}"> fixed in the code   </tspan><tspan fill="#7cc4ff">◆</tspan><tspan fill="{MUTED}"> left for you</tspan></text>')
        elif kind == 'muted':
            out.append(f'<text x="22" y="{ly}" font-family="{MONO}" font-size="14" fill="{MUTED}">{esc(text)}</text>')
        ly += 26
    out.append('</g>')
    return '\n'.join(out)

# 1. Banner
w, h = 1280, 640
s = head(w, h, 'checklist-seo-geo: a Claude Code plugin that audits and fixes your project with 917 SEO and GEO checks')
s += logo(64, 60, 40)
s += f'<text x="118" y="88" font-family="{MONO}" font-size="20" fill="{TEXT}" font-weight="600">checklist<tspan fill="{MUTED}">-seo-geo</tspan></text>\n'
s += f'<g transform="translate(64 150)"><rect width="196" height="32" rx="16" fill="none" stroke="{LIME}" stroke-opacity="0.6"/><circle cx="18" cy="16" r="4" fill="{LIME}"/><text x="32" y="21" font-family="{MONO}" font-size="13" fill="{LIME}">Claude Code plugin</text></g>\n'
s += f'<text font-family="{SANS}" font-size="54" font-weight="700" fill="{TEXT}" letter-spacing="-1.5"><tspan x="62" y="262">917 SEO &amp; GEO checks,</tspan><tspan x="62" y="332">applied by</tspan></text>\n'
s += f'<text x="62" y="402" font-family="{SANS}" font-size="54" font-weight="700" fill="{LIME}" letter-spacing="-1.5">Claude Code.</text>\n'
s += f'<text font-family="{SANS}" font-size="21" fill="{MUTED}"><tspan x="64" y="458">Audit and fix any codebase with the open checklist</tspan><tspan x="64" y="488">of checklist-seo-geo.com, one guide per check and per stack.</tspan></text>\n'
for i, (label, value) in enumerate([('checks', '917'), ('topics', '49'), ('stacks', '30'), ('languages', '4')]):
    x = 64 + i * 132
    s += f'<text x="{x}" y="566" font-family="{SANS}" font-size="30" font-weight="700" fill="{TEXT}">{value}</text><text x="{x}" y="592" font-family="{MONO}" font-size="13" fill="{MUTED}">{label}</text>\n'
s += terminal(686, 130, 530, 392, 'claude · my-shop', [
    ('cmd', '/checklist-seo-geo:audit https://my-shop.com'),
    ('muted', 'Stack: Next.js on Vercel · module: ecommerce'),
    ('muted', 'Checklist: critical and important checks'),
    ('gap', ''),
    ('ok', '03.01  Check robots.txt access and syntax'),
    ('ok', '04.13  Use self-referencing canonicals'),
    ('fix', '06.08  Enable Brotli/Gzip'),
    ('fix', '20.19  Implement Product, ProductGroup and Offer'),
    ('out', '03.12  Submit sitemaps to Google and Bing'),
    ('ok', '31.03  Configure robots.txt to match these goals'),
    ('gap', ''),
    ('legend', ''),
    ('muted', 'Report written to SEO-GEO-AUDIT.md'),
])
s += '\n</svg>\n'
open(f'{OUT}/banner.svg', 'w').write(s)

# 2. How it works
w, h = 1280, 360
s = head(w, h, 'How the plugin works')
s += f'<text x="64" y="74" font-family="{MONO}" font-size="14" fill="{LIME}" letter-spacing="2">HOW IT WORKS</text>\n'
steps = [
    ('1', 'Reads your project', ['Stack: framework, CMS,', 'server, CDN, host.', 'Type of site.']),
    ('2', 'Fetches the checklist', ['Markdown from', 'checklist-seo-geo.com,', 'filtered for your site.']),
    ('3', 'Fixes the code', ['Follows each guide for', 'your stack. One commit', 'per check, diff first.']),
    ('4', 'Writes the report', ['SEO-GEO-AUDIT.md:', 'status of every check,', "what's left for you."]),
]
cw, gap, x0, y0, ch = 262, 42, 64, 106, 200
for i, (n, title, body) in enumerate(steps):
    x = x0 + i * (cw + gap)
    s += f'<g transform="translate({x} {y0})"><rect width="{cw}" height="{ch}" rx="16" fill="{PANEL}" stroke="{LINE}"/>'
    s += f'<circle cx="38" cy="42" r="18" fill="{LIME}"/><text x="38" y="48" text-anchor="middle" font-family="{MONO}" font-size="16" font-weight="700" fill="{INK}">{n}</text>'
    s += f'<text x="22" y="100" font-family="{SANS}" font-size="21" font-weight="700" fill="{TEXT}">{esc(title)}</text>'
    for j, line in enumerate(body):
        s += f'<text x="22" y="{132 + j * 22}" font-family="{SANS}" font-size="15" fill="{MUTED}">{esc(line)}</text>'
    s += '</g>\n'
    if i < len(steps) - 1:
        ax = x + cw + 8
        s += f'<path d="M{ax} {y0 + ch/2}h{gap - 16}m-7 -7l7 7l-7 7" fill="none" stroke="{LIME}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>\n'
s += '</svg>\n'
open(f'{OUT}/how-it-works.svg', 'w').write(s)

# 3. Checklist chart (real numbers from content/checklist.json)
parts = [('SEO', 'Technical and editorial foundations', 18, 341), ('GEO', 'Visibility in generative engines', 10, 194),
         ('International', 'Multilingual SEO and GEO', 9, 162), ('Management', 'Measurement, quality, maintenance', 7, 136),
         ('Industry modules', 'Local, e-commerce, B2B, media, forums', 5, 84)]
prios = [('Critical', 348, LIME), ('Important', 510, '#8fb81f'), ('Complementary', 32, '#5d6b2a'), ('Experimental', 27, '#3a4020')]
w, h = 1280, 560
s = head(w, h, 'What the checklist covers: 917 checks in 49 topics')
s += f'<text x="64" y="74" font-family="{MONO}" font-size="14" fill="{LIME}" letter-spacing="2">WHAT IT CHECKS</text>\n'
s += f'<text x="64" y="118" font-family="{SANS}" font-size="32" font-weight="700" fill="{TEXT}">917 checks in 49 topics</text>\n'
maxv, bx, bw = 341, 400, 370
for i, (name, tag, topics, n) in enumerate(parts):
    y = 170 + i * 64
    s += f'<text x="64" y="{y + 4}" font-family="{SANS}" font-size="18" font-weight="600" fill="{TEXT}">{esc(name)}</text>'
    s += f'<text x="64" y="{y + 26}" font-family="{SANS}" font-size="13" fill="{MUTED}">{esc(tag)} · {topics} topics</text>'
    s += f'<rect x="{bx}" y="{y - 12}" width="{bw}" height="26" rx="6" fill="#1b1e22"/>'
    s += f'<rect x="{bx}" y="{y - 12}" width="{round(bw * n / maxv)}" height="26" rx="6" fill="{LIME}" fill-opacity="{1 - i * 0.13:.2f}"/>'
    s += f'<text x="{bx + round(bw * n / maxv) + 12}" y="{y + 7}" font-family="{MONO}" font-size="16" fill="{TEXT}">{n}</text>\n'
# priorities
px, py, pw = 870, 170, 346
s += f'<text x="{px}" y="{py + 4}" font-family="{SANS}" font-size="18" font-weight="600" fill="{TEXT}">By priority</text>'
s += f'<text x="{px}" y="{py + 26}" font-family="{SANS}" font-size="13" fill="{MUTED}">The audit starts with critical and important checks.</text>\n'
cx = px
for name, n, col in prios:
    seg = pw * n / 917
    s += f'<rect x="{cx:.1f}" y="{py + 48}" width="{max(seg - 2, 2):.1f}" height="30" rx="4" fill="{col}"/>'
    cx += seg
s += '\n'
for i, (name, n, col) in enumerate(prios):
    y = py + 120 + i * 40
    s += f'<rect x="{px}" y="{y - 13}" width="16" height="16" rx="4" fill="{col}"/><text x="{px + 28}" y="{y}" font-family="{SANS}" font-size="16" fill="{TEXT}">{name}</text><text x="{px + pw}" y="{y}" text-anchor="end" font-family="{MONO}" font-size="16" fill="{TEXT}">{n}</text>\n'
s += f'<line x1="64" y1="{h - 64}" x2="{w - 64}" y2="{h - 64}" stroke="{LINE}"/>'
s += f'<text x="64" y="{h - 30}" font-family="{SANS}" font-size="14" fill="{MUTED}">Each check has a guide: why it matters, how to verify it, how to implement it on 30 stacks (Apache, Nginx, Cloudflare, WordPress, Shopify, Laravel, Next.js…).</text>\n'
s += '</svg>\n'
open(f'{OUT}/checklist.svg', 'w').write(s)
print('ok')
