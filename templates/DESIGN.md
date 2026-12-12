---
spec: brand-spine/design-contract/1.0
org_scale: solo
lifecycle_state: candidate
tokens: ./tokens.dtcg.json
components_manifest: ./components.manifest.json
web_baseline: widely-available
companion_skills:
  optional:
    - modern-web-guidance
    - taste-skill
  precedence:
    - project-originals-and-human-decisions
    - web-platform-baseline-mwg
    - external-taste-heuristics
---

# DESIGN.md — 跨产品设计系统契约

> 数值正本位于 `./tokens.dtcg.json`，本文件只承载设计语言、用法边界、Web 交互栈与反 AI Slop 拒绝清单。严禁在实现中硬编码未声明的色值、字号或间距。

## 1. 设计本身（Design & Form）

- **色彩角色**：页面背景 `{semantic.surface.canvas}`，正文 `{semantic.ink.primary}`，次级说明 `{semantic.ink.muted}`，品牌强调 `{semantic.brand.accent}`。所有前景/背景组合须通过 WCAG 2.2 AA（正文 ≥ 4.5:1，大字 ≥ 3:1）。
- **排印与间距**：正文与标题字阶统一引用 `tokens.dtcg.json`，双语混排保留汉字行宽与标点呼吸感；圆角与间距仅取 `{primitive.radius.md}`、`{primitive.space.md}` 等已声明刻度。
- **视觉实证**：以同目录 `deck-specimen.html`、`publication-specimen.html` 与 `brand-book.html` 为视觉真值。

## 2. 附着内涵（Attached Intent · 可选）

- 仅记录人类对照样张确认过的取舍句（`A 而非 B`），不臆造企业文化或品牌故事。
- 若本项目暂无明确意图陈述，本节留白，不影响交付与实现。

## 3. Web 交互栈与四重不偏离（Web Interaction Stack）

- **意图（Intent）**：以项目原件决定界面情感基调与信息密度，不让通用 UI 框架默认皮肤覆盖品牌性格。
- **感官（Sensory）**：优先声明式 CSS 过渡、View Transitions 与物理缓动；所有动效必须配对 `prefers-reduced-motion: reduce` 静态终帧。
- **体验基线（Experience · 推荐协同 Chrome MWG）**：默认以浏览器 Baseline `widely-available` 为下限并渐进增强；优先使用原生 `<dialog>`、Popover API、`<details name>` 与语义化表单，减少手写脆弱 JS 轮子。
- **诚挚（Sincerity / 反 AI Slop · 推荐协同 `taste-skill`）**：
  - 拒绝通用紫蓝渐变、无意义三栏图标卡片与均等机械留白；
  - 任何关键页必须通过「换名即失效检验」——若只换名称与主色就能套给别的项目，重做版式；
  - 中文场景以本项目双语排印基础为准，不被外部英文排版假设覆盖。

## 4. 三重友好与 Figma / Stitch MCP 双向互转边界

- **命名同构**：DTCG 路径 `a.b.c` ↔ CSS `--a-b-c` ↔ Figma Variable `a/b/c`。
- **可无损互转区（Round-Trip Safe）**：`tokens.dtcg.json` 全部原子/语义变量与 Light/Dark 模式、`components.manifest.json` 的 Auto Layout 盒模型与 Variant 矩阵、页面文案与结构。
- **平台专有保护区（Platform-Only · 反向同步不覆盖）**：Web 原生 API/性能策略（MWG）、`animation-timeline: scroll()`、印刷 `@page` 出血与 ICC 配置、以及第 5 节的权利规章。
- **反向回流门禁**：人类在 Figma 或 Stitch 修订后，仅差量拉回可互转层，并重跑 `validate.py --contract` 与 WCAG 对比度核验；发现裸色值或对比度失败交人裁决。

## 5. 权利与规章（Rights & Governance · 发布闸门）

- 仅在 `pilot` / `active` 投用前强制冻结四元许可（受限主标严禁套用 CC BY / CC0；内容、字体 SPDX、代码令牌分轨声明）。
