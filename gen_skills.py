# -*- coding: utf-8 -*-
import re, io

P = 'index.html'
html = open(P, encoding='utf-8').read()

SVG_OPEN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'
SVG_CLOSE = '</svg>'

def svg(inner, cls=''):
    c = (' icon ' + cls.strip()) if cls.strip() else ' icon'
    return '<div class="%s">%s%s%s</div>' % (c.strip(), SVG_OPEN, inner, SVG_CLOSE)

# ---- 4 workflow cards (div with repo + MD links) ----
wf = [
  dict(name='UI UX Pro Max', slug='ui-ux-pro-max', ic='<rect x="3" y="3" width="18" height="18" rx="2"/><line x1="3" y1="9" x2="21" y2="9"/><line x1="9" y1="21" x2="9" y2="9"/>',
       icls='', desc_key='desc-uiux', repo=None, md='skills/ui-ux-pro-max/SKILL.md',
       repo_label='WorkBuddy 内置'),
  dict(name='Impeccable', slug='impeccable', ic='<path d="M12 3l1.8 4.6L18 9l-4.2 1.4L12 15l-1.8-4.6L6 9l4.2-1.4z"/><path d="M5 19l1.2 3.8L10 20l-3.8 1.2L5 25l-1.2-3.8L0 20l3.8-1.2z"/><path d="M19 15l1.2 3.8L24 20l-3.8 1.2L19 25l-1.2-3.8L14 20l3.8-1.2z"/>',
       icls='teal', desc_key='desc-impeccable', repo='https://github.com/pbakaus/impeccable', md='skills/impeccable/SKILL.md', repo_label='GitHub'),
  dict(name='React Bits', slug='react-bits', ic='<path d="M12 2l9 5v10l-9 5-9-5V7z"/><path d="M12 12l9-5"/><path d="M12 12v10"/><path d="M12 12L3 7"/>',
       icls='amber', desc_key='desc-reactbits', repo='https://github.com/DavidHDev/react-bits', md='skills/react-bits/SKILL.md', repo_label='GitHub'),
  dict(name='Karpathy', slug='karpathy-guidelines', ic='<polyline points="4 17 10 11 4 5"/><line x1="12" y1="19" x2="20" y2="19"/>',
       icls='', desc_key='desc-karpathy', repo='https://github.com/multica-ai/andrej-karpathy-skills', md='skills/karpathy-guidelines/SKILL.md', repo_label='GitHub'),
]

def wf_card(s):
    links = '        <div class="skill-links">\n'
    if s['repo']:
        links += '          <a href="%s" target="_blank" rel="noopener">%s 仓库 ↗</a>\n' % (s['repo'], s['repo_label'])
    else:
        links += '          <span class="skill-src">%s</span>\n' % s['repo_label']
    links += '          <a href="%s" target="_blank" rel="noopener">SKILL.md ↗</a>\n' % s['md']
    links += '        </div>\n'
    return (
'      <div class="card reveal">\n'
'        <span class="card-arrow">↗</span>\n'
'        %s\n'
'        <div class="card-body">\n'
'          <div class="card-header"><span class="card-name">%s</span><span class="card-badge badge-live">SKILL</span></div>\n'
'          <div class="card-desc" data-i18n="%s">%s</div>\n'
'          <span class="skill-cmd">skills install %s</span>\n'
'%s'
'        </div>\n'
'      </div>\n'
    ) % (svg(s['ic'], s['icls']), s['name'], s['desc_key'], s['name'], s['slug'], links)

# ---- 14 market cards ----
mk = [
  dict(name='GitHub', slug='github-api', ic='<circle cx="6" cy="6" r="2.5"/><circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="12" r="2.5"/><path d="M6 8.5v7"/><path d="M18 9.5a2.5 2.5 0 0 0-2.5-2.5H8.5"/>', icls='',
       dk='desc-github', dz='通过 GitHub API 自动化仓库、Issue 与 PR 管理', de='Automate repos, issues & PRs via GitHub API'),
  dict(name='Code Review', slug='code-review', ic='<path d="M9 11l3 3 8-8"/><path d="M21 12v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11"/>', icls='teal',
       dk='desc-codereview', dz='AI 代码审查：发现隐患、坏味道与改进建议', de='AI code review: catch risks, smells & improvements'),
  dict(name='Code', slug='code', ic='<polyline points="8 7 4 12 8 17"/><polyline points="16 7 20 12 16 17"/>', icls='amber',
       dk='desc-code', dz='通用编程助手，从原型到生产实现', de='General coding assistant from prototype to production'),
  dict(name='Test Runner', slug='test-runner', ic='<path d="M9 3h6"/><path d="M10 3v6l-5 9a2 2 0 0 0 2 3h10a2 2 0 0 0 2-3l-5-9V3"/><path d="M7 15h10"/>', icls='',
       dk='desc-testrunner', dz='运行、调试测试并分析覆盖率', de='Run, debug tests & analyze coverage'),
  dict(name='Design To Code', slug='design-to-code', ic='<rect x="3" y="3" width="18" height="18" rx="2"/><path d="M3 9h18"/><path d="M9 21V9"/>', icls='teal',
       dk='desc-dtcode', dz='将设计稿转换为可维护的前端代码', de='Convert designs into maintainable frontend code'),
  dict(name='Browser Automation', slug='browser-automation', ic='<rect x="3" y="4" width="18" height="16" rx="2"/><line x1="3" y1="8" x2="21" y2="8"/><circle cx="6" cy="6" r="0.6"/><circle cx="9" cy="6" r="0.6"/>', icls='amber',
       dk='desc-browserauto', dz='浏览器自动化：抓取、填表与流程编排', de='Browser automation: scraping, forms & workflows'),
  dict(name='SEO', slug='seo', ic='<circle cx="11" cy="11" r="7"/><line x1="21" y1="21" x2="16" y2="16"/><polyline points="8 11 11 14 15 9"/>', icls='',
       dk='desc-seo', dz='站点审计 + 内容写作 + 竞品分析', de='Site audit + content writing + competitor analysis'),
  dict(name='Summarize', slug='summarize', ic='<path d="M6 3h9l4 4v14H6z"/><line x1="9" y1="11" x2="15" y2="11"/><line x1="9" y1="15" x2="15" y2="15"/><line x1="9" y1="8" x2="12" y2="8"/>', icls='teal',
       dk='desc-summarize', dz='长文、文档与网页的智能摘要', de='Smart summaries for long text, docs & web'),
  dict(name='Data Analysis', slug='data-analysis', ic='<line x1="4" y1="20" x2="20" y2="20"/><rect x="6" y="11" width="3" height="6"/><rect x="11" y="7" width="3" height="10"/><rect x="16" y="3" width="3" height="14"/>', icls='amber',
       dk='desc-dataanalysis', dz='数据分析与可行动洞察生成', de='Data analysis with actionable insights'),
  dict(name='Translate', slug='translate', ic='<circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>', icls='',
       dk='desc-translate', dz='多语言翻译与本地化', de='Multilingual translation & localization'),
  dict(name='Research Cog', slug='research-cog', ic='<path d="M4 5a2 2 0 0 1 2-2h12v16H6a2 2 0 0 0-2 2z"/><line x1="9" y1="3" x2="9" y2="19"/>', icls='teal',
       dk='desc-researchcog', dz='深度研究：检索、综合与引用', de='Deep research: retrieval, synthesis & citations'),
  dict(name='Brainstorming', slug='brainstorming', ic='<path d="M9 18h6"/><path d="M10 21h4"/><path d="M12 3a6 6 0 0 0-4 10c1 1 1.5 2 1.5 3h5c0-1 .5-2 1.5-3A6 6 0 0 0 12 3z"/>', icls='amber',
       dk='desc-brainstorm', dz='头脑风暴与创意发散助手', de='Brainstorming & ideation partner'),
  dict(name='Obsidian', slug='obsidian', ic='<path d="M12 3l8 5v8l-8 5-8-5V8z"/>', icls='',
       dk='desc-obsidian', dz='Obsidian 笔记管理与知识库联动', de='Obsidian notes & knowledge base integration'),
  dict(name='Data Visualization', slug='data-visualization-2', ic='<path d="M12 3v9h9a9 9 0 0 0-9-9z"/><path d="M12 12l5 5"/>', icls='teal',
       dk='desc-dataviz', dz='数据可视化图表与看板生成', de='Generate data viz charts & dashboards'),
]

def mk_card(s):
    return (
'      <a class="card reveal" href="https://clawhub.ai/skills/%s" target="_blank">\n'
'        <span class="card-arrow">↗</span>\n'
'        %s\n'
'        <div class="card-body">\n'
'          <div class="card-header"><span class="card-name">%s</span><span class="card-badge badge-live">HUB</span></div>\n'
'          <div class="card-desc" data-i18n="%s">%s</div>\n'
'          <span class="skill-cmd">skills install %s</span>\n'
'        </div>\n'
'      </a>\n'
    ) % (s['slug'], svg(s['ic'], s['icls']), s['name'], s['dk'], s['dz'], s['slug'])

# ---- assemble grid ----
skills_sec = html.index('<section class="section" id="skills">')
grid_open = html.index('<div class="skills-grid">', skills_sec)
grid_open_end = grid_open + len('<div class="skills-grid">')
uiux_idx = html.index('<a class="card reveal" href="skills/ui-ux-pro-max/SKILL.md"')
clawhub_cards = html[grid_open_end:uiux_idx]
grid_close = html.index('</div>\n  </div>\n</section>', skills_sec)

new_inner = clawhub_cards
for s in wf:
    new_inner += wf_card(s)
for s in mk:
    new_inner += mk_card(s)

html = html[:grid_open_end] + new_inner + html[grid_close:]

# ---- i18n entries ----
zh_block = ''
en_block = ''
for s in mk:
    zh_block += "    '%s': '%s',\n" % (s['dk'], s['dz'])
    en_block += "    '%s': '%s',\n" % (s['dk'], s['de'])

# insert zh before '  },' that closes zh dict (the one right after desc-karpathy)
zh_close = html.index("    'desc-karpathy': '代码规范四原则：想清楚、极简、精准改动、目标驱动'\n  },")
html = html[:zh_close] + zh_block + html[zh_close:]

# en close: find the en dict closing '  }\n};' after desc-karpathy en
en_karpathy = html.index("    'desc-karpathy': 'Code guidelines: think, simplify, surgical, goal-driven'")
en_close = html.index('  }\n};', en_karpathy)
html = html[:en_close] + en_block + html[en_close:]

# ---- CSS for skill-links ----
css = """
.skill-links { display: flex; flex-wrap: wrap; gap: 8px; margin-top: 12px; }
.skill-links a, .skill-src { font-size: 12px; font-weight: 500; color: var(--ink-subtle); text-decoration: none; border: 1px solid var(--hairline); padding: 3px 10px; border-radius: 9999px; transition: 0.18s; }
.skill-links a:hover { color: var(--ink); border-color: var(--hairline-strong); background: var(--surface-1); }
"""
# inject before '</style>'
style_idx = html.rindex('</style>')
html = html[:style_idx] + css + html[style_idx:]

open(P, 'w', encoding='utf-8').write(html)

# ---- write README ----
readme = '''# KAKI 产品矩阵 · 技能市场参考（Skills Marketplace）

本目录收录页面「AI Agent 技能市场」板块所用技能的**来源网址（仓库）与 SKILL.md 文件**，便于：
1. 开发者在搜索 skills 时能被检索到本页；
2. 团队自己安装、复用方便。

## 一、四步工作流技能（本站运用，含完整 SKILL.md）

| 技能 | 来源仓库（网址） | 本仓库 MD 文件 | 安装命令 |
|------|----------------|---------------|----------|
| UI UX Pro Max | WorkBuddy 内置技能 | [SKILL.md](ui-ux-pro-max/SKILL.md) | `skills install ui-ux-pro-max` |
| Impeccable | https://github.com/pbakaus/impeccable | [SKILL.md](impeccable/SKILL.md) | `skills install impeccable` |
| React Bits | https://github.com/DavidHDev/react-bits | [SKILL.md](react-bits/SKILL.md) | `skills install react-bits` |
| Karpathy | https://github.com/multica-ai/andrej-karpathy-skills | [SKILL.md](karpathy-guidelines/SKILL.md) | `skills install karpathy-guidelines` |

## 二、ClawHub / SkillHub 精选技能（开发者向）

页面卡片统一链接 `https://clawhub.ai/skills/<slug>`，安装命令 `skills install <slug>`。

| 技能 | Slug | 类别 | 主页 |
|------|------|------|------|
| Taste | taste | 审美 | https://clawhub.ai/skills/taste |
| Figma | openclaw-figma | 设计 | https://clawhub.ai/skills/openclaw-figma |
| Web Deploy | web-deploy | 部署 | https://clawhub.ai/skills/web-deploy |
| GitHub | github-api | 开发 | https://clawhub.ai/skills/github-api |
| Code Review | code-review | 开发 | https://clawhub.ai/skills/code-review |
| Code | code | 开发 | https://clawhub.ai/skills/code |
| Test Runner | test-runner | 开发 | https://clawhub.ai/skills/test-runner |
| Design To Code | design-to-code | 设计→代码 | https://clawhub.ai/skills/design-to-code |
| Browser Automation | browser-automation | 自动化 | https://clawhub.ai/skills/browser-automation |
| SEO | seo | 增长 | https://clawhub.ai/skills/seo |
| Summarize | summarize | 知识 | https://clawhub.ai/skills/summarize |
| Data Analysis | data-analysis | 数据 | https://clawhub.ai/skills/data-analysis |
| Translate | translate | 内容 | https://clawhub.ai/skills/translate |
| Research Cog | research-cog | 研究 | https://clawhub.ai/skills/research-cog |
| Brainstorming | brainstorming | 效率 | https://clawhub.ai/skills/brainstorming |
| Obsidian | obsidian | 知识 | https://clawhub.ai/skills/obsidian |
| Data Visualization | data-visualization-2 | 数据 | https://clawhub.ai/skills/data-visualization-2 |
'''
open('skills/README.md', 'w', encoding='utf-8').write(readme)

print("OK: grid rebuilt, i18n + %d market cards + 4 workflow cards + README" % len(mk))
