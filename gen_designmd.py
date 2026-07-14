import io
p = 'index.html'
h = open(p, encoding='utf-8').read()

# ---------- 1. CSS ----------
css = """
/* DESIGN.md library (awesome-design-md) */
.design-hero {
  display: flex; justify-content: space-between; align-items: center; gap: 24px;
  padding: 26px 30px;
  background: linear-gradient(135deg, rgba(59,130,246,.10), rgba(16,185,129,.08));
  border: 1px solid var(--hairline-strong); border-radius: 16px;
  text-decoration: none; color: var(--ink);
  transition: border-color .25s ease, transform .25s ease;
}
.design-hero:hover { border-color: var(--brand); transform: translateY(-2px); }
.design-hero h3 { font-size: 22px; margin: 6px 0 8px; letter-spacing: -.4px; }
.design-hero p { color: var(--ink-muted); font-size: 14px; max-width: 580px; line-height: 1.5; }
.design-hero .stars {
  flex: none; font-size: 17px; font-weight: 700; color: #f5c518;
  background: rgba(245,197,24,.12); padding: 9px 15px; border-radius: 999px; white-space: nowrap;
}
.design-grid {
  display: grid; grid-template-columns: repeat(auto-fill, minmax(160px, 1fr));
  gap: 12px; margin-top: 22px;
}
.design-card {
  display: flex; flex-direction: column; gap: 6px;
  padding: 16px 18px; background: var(--surface-2);
  border: 1px solid var(--hairline); border-radius: 12px;
  text-decoration: none; color: var(--ink);
  transition: border-color .25s ease, transform .25s ease, box-shadow .25s ease;
}
.design-card:hover {
  border-color: var(--brand); transform: translateY(-3px);
  box-shadow: 0 12px 30px -16px rgba(0,0,0,.6);
}
.design-card .name { font-weight: 600; font-size: 15px; }
.design-card .tag {
  font-size: 11px; color: var(--ink-subtle); display: inline-flex; align-items: center; gap: 6px;
}
.design-card .dot { width: 6px; height: 6px; border-radius: 50%; background: var(--accent-teal); }
.design-all {
  display: inline-block; margin-top: 18px; color: var(--brand);
  font-weight: 600; font-size: 14px; text-decoration: none;
}
.design-all:hover { color: var(--brand-hover); }
"""
assert '</style>' in h
h = h.replace('</style>', css + '</style>', 1)

# ---------- 2. Section ----------
brands = [
    ("Linear", "linear.app"), ("Stripe", "stripe"), ("Vercel", "vercel"),
    ("Notion", "notion"), ("Apple", "apple"), ("Figma", "figma"),
    ("Tesla", "tesla"), ("Shopify", "shopify"), ("Spotify", "spotify"),
    ("Airbnb", "airbnb"), ("BMW", "bmw"), ("Supabase", "supabase"),
]
cards = []
for name, folder in brands:
    url = "https://github.com/VoltAgent/awesome-design-md/blob/main/design-md/%s/DESIGN.md" % folder
    cards.append(
        '      <a class="design-card reveal" href="%s" target="_blank" rel="noopener">\n'
        '        <span class="name">%s</span>\n'
        '        <span class="tag"><span class="dot"></span>DESIGN.md</span>\n'
        '      </a>' % (url, name)
    )
cards_html = "\n".join(cards)

section = """<section class="section" id="design-md">
  <div class="container">
    <div class="section-header reveal">
      <div class="eyebrow" data-i18n="dm-eyebrow">DESIGN.md 设计系统库</div>
      <h2 class="section-title" data-i18n="dm-title">73 个真实品牌的设计系统</h2>
      <p class="section-desc" data-i18n="dm-desc">把任意 DESIGN.md 丢进项目根目录，AI 编码代理即可生成视觉一致的 UI</p>
    </div>

    <a class="design-hero reveal" href="https://github.com/VoltAgent/awesome-design-md" target="_blank" rel="noopener">
      <div>
        <div class="eyebrow">VoltAgent / awesome-design-md</div>
        <h3>Awesome DESIGN.md</h3>
        <p>A curated collection of DESIGN.md files analyzed from popular brand design systems. Copy one in and let your AI agent build a matching UI. 101.6k&#9733; on GitHub.</p>
      </div>
      <div class="stars">&#9733; 101.6k</div>
    </a>

    <div class="design-grid">
%s
    </div>

    <a class="design-all" href="https://github.com/VoltAgent/awesome-design-md/tree/main/design-md" target="_blank" rel="noopener" data-i18n="dm-all">查看全部 73 个 DESIGN.md &#8594;</a>
  </div>
</section>

""" % cards_html

marker = '<section class="cta" id="cta">'
assert marker in h, "cta marker not found"
h = h.replace(marker, section + marker, 1)

# ---------- 3. i18n ----------
# zh
zh_anchor = "    'cta-btn': '开始使用 →'"
assert zh_anchor in h
zh_block = """    'dm-eyebrow': 'DESIGN.md 设计系统库',
    'dm-title': '73 个真实品牌的设计系统',
    'dm-desc': '把任意 DESIGN.md 丢进项目根目录，AI 编码代理即可生成视觉一致的 UI',
    'dm-all': '查看全部 73 个 DESIGN.md →',"""
h = h.replace(zh_anchor, zh_anchor + "\n" + zh_block, 1)

# en
en_anchor = "  }\n};"
en_idx = h.rindex(en_anchor)
en_block = """    'dm-eyebrow': 'DESIGN.md Design System Library',
    'dm-title': '73 Real Brand Design Systems',
    'dm-desc': 'Drop any DESIGN.md into your project root and your AI coding agent generates a visually consistent UI',
    'dm-all': 'View all 73 DESIGN.md files →',"""
h = h[:en_idx] + en_block + "\n" + h[en_idx:]

open(p, 'w', encoding='utf-8').write(h)
print("OK: design-md section added")
print("brands:", len(brands))
print("has design-hero:", 'design-hero' in h)
print("has 101.6k:", '101.6k' in h)
print("blob links:", h.count('awesome-design-md/blob/main/design-md'))
print("bytes:", len(h.encode()))
