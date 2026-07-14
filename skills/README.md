# KAKI 产品矩阵 · 技能市场参考（Skills Marketplace）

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

## 三、DESIGN.md 设计系统库（awesome-design-md）

- **来源仓库（网址）**：https://github.com/VoltAgent/awesome-design-md （**101.6k ★**）
- **是什么**：收录 73 个真实品牌的 `DESIGN.md` 设计系统文件——纯文本设计系统文档，AI 编码代理读它即可生成视觉一致的 UI（Google Stitch 提出的概念）。
- **全部 MD 文件目录**：https://github.com/VoltAgent/awesome-design-md/tree/main/design-md （每个品牌一个子目录，内含 `DESIGN.md` + `README.md`）
- **单文件示例**：`https://github.com/VoltAgent/awesome-design-md/blob/main/design-md/<brand>/DESIGN.md`
- **页面已嵌入**：「DESIGN.md 设计系统库」板块 = 仓库卡（含 ★ 数）+ 12 个精选品牌卡（Linear / Stripe / Vercel / Notion / Apple / Figma / Tesla / Shopify / Spotify / Airbnb / BMW / Supabase，每张直链其 `DESIGN.md`）+「查看全部 73 个 →」链接
- **用途**：把任意 `DESIGN.md` 丢进项目根目录，对 AI 说「照这个风格做」，即生成高质感、风格一致的 UI。与首页「UI UX Pro Max 定设计系统」形成闭环。
