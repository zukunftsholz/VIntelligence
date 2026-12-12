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

# DESIGN.md — Kestrel Press（隼印社 · 最小契约示例）

> 数值正本位于 `./tokens.dtcg.json`，本文件只承载设计语言、用法边界与 Web 交互栈。所有色值、间距与圆角均引用 DTCG 令牌，不硬编码裸 hex。

## 1. 设计本身（Design & Form）

- **色彩角色**：纸面背景 `{semantic.surface.canvas}`，正文墨色 `{semantic.ink.primary}`，次级注记 `{semantic.ink.muted}`，版记强调 `{semantic.brand.accent}`。明暗双模式均须满足 WCAG 2.2 AA（正文 ≥ 4.5:1）。
- **排印与节奏**：间距与圆角取 `{primitive.space.sm}`、`{primitive.space.md}`、`{primitive.space.lg}` 与 `{primitive.radius.md}`，以平直版面和细线分隔建立刊物秩序，不用大圆角阴影卡片。

## 2. 附着内涵（Attached Intent · 可选）

- 纸面优先、少装饰，保留手工小志（zine）的阅读呼吸感；不预设额外组织宣言。

## 3. Web 交互栈（Web Interaction Stack）

- **意图（Intent）**：版式围绕长文目录与刊号索引展开，避免通用 SaaS 仪表盘皮肤。
- **感官（Sensory）**：优先声明式 CSS 过渡，动效须配对 `prefers-reduced-motion: reduce` 静态终帧。
- **体验基线（Experience）**：以浏览器 Baseline `widely-available` 为下限，优先使用原生 `<details name>`、语义化表单与 `<dialog>`。
- **诚挚（Sincerity / 反 AI Slop）**：拒绝紫蓝渐变、无意义三栏图标卡片与均等机械留白。

## 4. 三重友好与双向互转边界

- **命名同构**：DTCG 路径 `a.b.c` ↔ CSS `--a-b-c` ↔ Figma Variable `a/b/c`。
- **反向回流门禁**：在 Figma 或 Stitch 修订后，仅差量回流可互转层并重跑 `python tools/spine.py contract examples/minimal --strict`。

## 5. 权利与规章（Rights & Governance · 发布闸门）

- 当前处于 `candidate` 阶段，仅作最小契约示例；若进入 `pilot` / `active` 投用，须冻结四元许可并补齐签字。
