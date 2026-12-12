# R2 · Web 交互、界面规范与设计系统在 Brand Spine 中的架构定位调研

> 调研定位：面向技术向与公益性组织（开源社区、NPO、科技企业）的品牌系统框架 **Brand Spine**，检验 Web 无障碍、设计令牌、设计系统分层、网页平台标准、反暗黑模式及开源可执行资产在五层架构（L0–L4 + 实体层）中的归属边界与接口宽度。
> 调研日期：2026-12-10｜方法：一手规范与仓库源码优先，主动排查架构假设的反例与回流失效点。

---

## 1. 范围与方法

### 1.1 调研范围
1. **无障碍标准与法规**：WCAG 2.2（及 2.1 / 3.0 草案状态）、WAI-ARIA 1.2/1.3、EN 301 549、Revised Section 508、欧盟无障碍法案（EAA）。
2. **设计令牌标准与设计系统分层**：DTCG 2025.10（Format / Color / Resolver）、Style Dictionary，以及 10 个亲读官方页或官方仓库文档的设计系统（Wikimedia Codex、Red Hat RHDS、Mozilla Protocol、GOV.UK、USWDS、GitHub Primer、IBM Carbon、Material 3 / Material Web、Adobe Spectrum、Shopify Polaris），另附 3 个因 403/SPA 仅核实 npm 元数据或次级来源的系统（Atlassian、GitLab Pajamas、Firefox Acorn）。
3. **网页平台标准与伦理/合规归属**：HTML/CSS/ARIA 语义、i18n（`lang` / `dir` / 字体后备）、Core Web Vitals、隐私/Cookie 同意（ePrivacy + GDPR + EDPB）、反暗黑模式（FTC / EU DSA / deceptive.design / WCAG 3.0）、Open Graph / favicon / Web App Manifest / `maskable` 图标、用户偏好媒体查询（`prefers-color-scheme` / `prefers-reduced-motion` / `prefers-contrast` / `forced-colors`）。
4. **开源与公益项目的可执行品牌交付**：核实 7 个开源/公益仓库与文档工具链（Wikimedia Codex、Red Hat `@rhds/tokens`、Mozilla Protocol、GitHub `@primer/primitives`、Creative Commons `vocabulary`、CNCF `artwork`、Python `python-docs-theme` & Kubernetes `website` / Docusaurus / MkDocs Material）。
5. **架构位置与「四样窄接口」压力测试**：对照 `docs/01-architecture.md`、`docs/04-total-architecture.md`、`templates/brand.json` 与 `tools/validate.py` 做反例检验。

### 1.2 实际读取来源统计与置信度标准
- **亲读一手来源总数：68 份**
  - 复核前任缓存的 W3C 原文：**4 份**（WCAG 2.2 REC 全文、WCAG 3.0 WD 全文、What's New in WCAG 2.2、W3C DTCG 社区组主页）。
  - 本次拉取并阅读的一手网页、官方 GitHub Markdown/MDX 与 npm 注册表元数据：**64 份**（HTTP 200 且正文 > 200 字符）。
- **受限来源（未绕过，见 §6）**：
  - HTTP 403 / 429 / 202：**10 项**（Wikimedia Codex 经官方 GitHub 镜像补读；CSS Media Queries / Manifest / HTML `lang`/`dir` / ARIA 经 MDN 官方文档补读；EUR-Lex 法规全文未直读）。
  - 前端 SPA 空壳（HTTP 200 仅极简 HTML）：**3 项**（`m3.material.io`、`atlassian.design`、`acorn.firefox.com`；前两项分别以 `material-components/material-web` 官方仓库与 `@atlaskit/tokens` npm 元数据补证）。
- **置信度标准**：
  - **高**：亲读标准全文、官方站点正文、官方 GitHub 文档或 npm 原始 JSON。
  - **中**：主站受阻或为 SPA，但经官方镜像、关联文档（MDN、EC 政策页、FTC 新闻稿）或多源检索交叉核实。
  - **低**：未亲读原文，仅据次级检索摘要，文中标「待复核」。

---

## 2. 发现表

### 2.1 无障碍标准与法规

| 标准/案例 | 规定什么 | 版本/日期 | 来源 URL | 置信度 |
|---|---|---|---|---|
| WCAG 2.2 | W3C 推荐标准；向后兼容 2.1/2.0，新增 9 条 SC（AA 级含 2.4.11 焦点不被完全遮挡、2.5.7 拖拽替代、2.5.8 目标尺寸 ≥ 24×24 CSS px、3.3.8 无障碍认证等），废除 4.1.1 Parsing。直接影响品牌的条款：**1.4.1** 不单靠颜色传意（A）；**1.4.3** 正文对比 ≥ 4.5:1、大字 ≥ 3:1，**豁免 Logotypes（标识/品牌名文字无对比度要求）**（AA）；**1.4.5** 禁用文本图片，**Logotypes 豁免**（AA）；**1.4.11** UI 组件与关键图形对象对比 ≥ 3:1（AA）；**2.2.2** 自动运动 > 5s 须可暂停/停止/隐藏（A）；**2.3.1** 闪烁 ≤ 3 次/秒（A）；**2.3.3** 交互触发动效可关闭（**属 AAA，非 AA**）。 | W3C REC 2024-12-12（初版 2023-10-05） | https://www.w3.org/TR/WCAG22/ ; https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/ | 高 |
| WCAG 3.0 | 仍为 **Working Draft**，官方声明距完成仍有数年、不得作为正式标准引用。采用单核心合规门槛（Core requirements）+ 6 档信息性 Reporting；2.2.1 文本外观仍含 `@@ [values to be determined]` 占位符；2.6.1 将 > 5s 视觉运动纳入 Core；**2.9.3 Avoid deception** 已将「预勾选可见（Core）」与「反欺骗可用性测试/专家评审（Assertion）」写入草案。 | W3C WD 2026-09-10 | https://www.w3.org/TR/wcag-3.0/ | 高 |
| WAI-ARIA 1.2 / 1.3 | 定义辅助技术语义角色、状态与属性；MDN 指出原生 `<button>`/`<input>` 自带键盘可及性，用 `<div>`+ARIA 仿制须补齐全部键盘交互；1.2 为 W3C REC（2023-06-06），1.3 为编辑草案。 | ARIA 1.2 REC 2023-06-06；1.3 草案 | https://developer.mozilla.org/en-US/docs/Web/Accessibility/ARIA （W3C 原页 403，见 §6） | 中 |
| Revised Section 508（美国） | 联邦 ICT 法规；条款 **E205.4**（电子内容）与 **E207.2**（软件）引用 **WCAG 2.0 Level A & AA**（非 Web 文档豁免 4 条）。USWDS 确认 2.0 AA 仍是联邦法定底线，实务向 2.1/2.2 AA 靠拢。 | 2017 修订、2018 生效（现行） | https://www.access-board.gov/ict/ ; https://designsystem.digital.gov/documentation/accessibility/ | 高 |
| EN 301 549（欧盟协调标准） | 欧盟委员会官网确认：当前具欧盟法定推定合规效力的协调标准仍为 **v3.2.1**（对齐 WCAG 2.1 AA）；同时**明确否定无障碍浮层（Accessibility Overlays）**，要求源码修复。据检索，ETSI 已于 2026-09-02 发 **v4.1.1**（对齐 WCAG 2.2 AA 并映射 EAA），待刊载欧盟官方公报（OJEU）后方可替代 v3.2.1。 | v3.2.1（2021-03，现行法定）；v4.1.1（2026-09-02 发布，待 OJEU 刊载） | https://digital-strategy.ec.europa.eu/en/policies/web-accessibility （v4.1.1 状态见 §6） | 高（v3.2.1）/ 低（v4.1.1 刊载态） |
| 欧盟无障碍法案（EAA, Directive 2019/882） | 2025-06-28 起适用，覆盖面向欧盟消费者的私营部门关键产品与服务（含电商网站/移动应用）；对**提供服务的微型企业**（员工 < 10 且年营业额或资产总额 ≤ 200 万欧元）设法定豁免（不豁免硬件制造商）。 | Directive (EU) 2019/882；2025-06-28 适用 | https://digital-strategy.ec.europa.eu/en/policies/web-accessibility （EUR-Lex 原文 202 受阻，见 §6） | 中 |

### 2.2 设计令牌标准与设计系统分层（10 个一手核实 + 3 个受限补充）

| 标准/案例 | 规定什么 | 版本/日期 | 来源 URL | 置信度 |
|---|---|---|---|---|
| W3C DTCG 规范 2025.10（3 模块） | 拆为 **Format**（`$value`/`$type`/`$description`/`$extensions`/`$deprecated`、组继承与 JSON Pointer 引用）、**Color**（CSS Color 4 色彩空间含 sRGB/Display P3/OKLCH/OKLAB，§7.1 推荐三层 `Base → Alias → Component`）、**Resolver**（`.resolver.json` 用 `sets` 与 `modifiers` 处理明暗/高对比/多品牌，警示非正交 modifier 如 `theme` 与 `brand` 同改 `color.button` 时数组顺序决定胜负）。原文声明：**“It is not a W3C Standard nor is it on the W3C Standards Track”**（属 Final Community Group Report）。 | 2025.10（2025-10-28） | https://www.designtokens.org/TR/2025.10/format/ ; https://www.designtokens.org/TR/2025.10/color/ ; https://www.designtokens.org/TR/2025.10/resolver/ ; https://www.w3.org/community/design-tokens/ | 高 |
| Style Dictionary | 令牌编译工具；v4 支持 DTCG `$value/$type/$description`（不可与旧 `value/type` 混用），官网提示 2025.10 最新格式尚未完全支持，在 v5 开发中。 | v4（v5 开发中，2026 在读） | https://styledictionary.com/info/tokens/ ; https://styledictionary.com/info/dtcg/ | 高 |
| Wikimedia Codex | 三层：**Option tokens**（原始值宇宙，如 `color.blue700: #36c`，存 `themes/wikimedia-ui.json`，**禁止组件直接用**）→ **Decision tokens**（语义决策，如 `color-progressive`，存 `application.json`）→ **Component tokens**（单用途例外，如 `color-link-red`，存 `components.json`）。**ADR 08**：区分 **Theme**（完整品牌外观，定义在 Option 层）与 **Mode**（暗色/高对比/字号模式，在 Decision 层覆盖子集，**替代值仍取自同一 Theme 的 Option 层**）；单跳引用确保组件自动继承各模式。 | `@wikimedia/codex-design-tokens@2.8.0`；ADR 08（2024-02-26） | https://raw.githubusercontent.com/wikimedia/design-codex/main/packages/codex-docs/docs/design-tokens/definition-and-structure.md ; https://raw.githubusercontent.com/wikimedia/design-codex/main/packages/codex-docs/docs/using-codex/adrs/08-adr-color-modes.md | 高 |
| Red Hat Design System（RHDS） | 三层且**按 npm 包物理切分所有权**：**Global tokens**（`--rh-brand-red-500`）→ **Semantic tokens**（`--rh-color-surface-lightest`），前两层发布于 `@rhds/tokens`；**Element tokens**（`--rh-cta-color-primary`）不进令牌包，随组件发于 `@rhds/elements`。 | RHDS Docs v5.0.0；`@rhds/tokens@3.2.0` | https://ux.redhat.com/tokens/ ; https://raw.githubusercontent.com/RedHat-UX/red-hat-design-tokens/main/README.md | 高 |
| Mozilla Protocol | 面向 Mozilla 与 Firefox 营销官网的多品牌系统；经 `:root` CSS 变量与 Sass `$brand-theme: 'mozilla' \| 'firefox'` 切换双品牌（字体、色板、字阶归品牌主题），叠加 `standard` / `condensed` 双字阶及组件级暗色类 `mzp-t-dark`；另设 `X-LocaleSpecific` + `font-display: swap` 处理非拉丁后备。浏览器产品 UI 拆给 **Firefox Acorn**。 | `@mozilla-protocol/core@22.0.0`；`@mozilla-protocol/tokens@7.0.0` | https://raw.githubusercontent.com/mozilla/protocol/main/docs/01-fundamentals/02-themes.md ; https://raw.githubusercontent.com/mozilla/protocol/main/docs/01-fundamentals/05-design-tokens.md | 高 |
| GOV.UK Design System & Service Manual | 分离 **Functional colours**（`govuk-functional-colour("brand" \| "link" \| "error" \| "focus")`）、**GOV.UK web palette**（`govuk-colour("blue", $variant: "tint-25")`）与部门专属色（`$govuk-colours-organisations`）；**以域名硬切品牌与 UI**：非 `gov.uk` 服务可复用全部前端代码与交互模式，但**禁止使用皇冠/GOV.UK 标识、GDS Transport 字体与 GOV.UK 品牌色**，另供 `Generic header` 剥离品牌。 | 2026 在读（引用 WCAG 2.2 SC 1.4.3） | https://design-system.service.gov.uk/styles/colour/ ; https://www.gov.uk/service-manual/design/making-your-service-look-like-govuk | 高 |
| U.S. Web Design System（USWDS） | 两层：**System tokens**（离散预设标尺）→ **Theme settings tokens**（`$theme-*` Sass 变量，如边距、字体族、色板角色），组件只消费 `$theme-*`。无障碍页明言 *“We test our work. You need to test yours”*，并按 VPAT 2.5 发组件级 ACR。 | USWDS 3.11.0（ACR 2025-05） | https://designsystem.digital.gov/design-tokens/ ; https://designsystem.digital.gov/documentation/accessibility/ | 高 |
| GitHub Primer（`@primer/primitives`） | 两层：`base/`（尺寸、字号、动效）→ `functional/`（语义主题与空间）。内置 **9 套明暗/高对比/色盲主题 CSS**（light/dark 各自的 default、high-contrast、colorblind、tritanopia 及 dark-dimmed）；用 Style Dictionary + DTCG `$extensions`（`org.primer.figma`）同步 Figma，CI 跑 `a11y-contrast.yml` 对比度校验。 | `@primer/primitives@11.10.1` | https://raw.githubusercontent.com/primer/primitives/main/README.md ; https://registry.npmjs.org/@primer/primitives/latest | 高 |
| IBM Carbon | **IBM Design Language** 持有原始色板（`$blue-60`、`Gray 10..100`）；**Carbon Themes**（`@carbon/themes`：White / Gray 10 / Gray 90 / Gray 100）定义跨主题语义角色（**Core tokens**：`$interactive` / `$text-primary` / `$icon-primary` / `$background`）+ 少量隔离的 **Component tokens** + AI tokens。动效分 **Productive**（高效微交互）vs **Expressive**（关键时刻/品牌表现），状态动效均须有静态表达；数据可视化色板从 IBM Design Language 精选，单色序列在浅/深主题明暗反转。 | `@carbon/themes@11.87.0` | https://raw.githubusercontent.com/carbon-design-system/carbon-website/main/src/pages/elements/themes/overview.mdx ; https://raw.githubusercontent.com/carbon-design-system/carbon-website/main/src/pages/elements/color/tokens.mdx ; https://raw.githubusercontent.com/carbon-design-system/carbon-website/main/src/pages/elements/motion/overview.mdx ; https://raw.githubusercontent.com/carbon-design-system/carbon-website/main/src/pages/data-visualization/color-palettes/index.mdx | 高 |
| Material 3 / Material Web | 三层：`Reference`（`--md-ref-typeface-brand` vs `--md-ref-typeface-plain`）→ `System`（`--md-sys-color-*` / `typescale` / `shape-corner` / `motion`）→ `Component`（无 `comp` 前缀，如 `--md-filled-button-container-shape`）。将 **Shape（圆角家族）** 放进 System 品牌性格层。 | 文档复核日 2026-07-31 | https://raw.githubusercontent.com/material-components/material-web/main/docs/theming/README.md | 高 |
| Adobe Spectrum（`spectrum-design-data`） | 由 `spectrum-tokens` 升级为完整设计数据仓（Spectrum 2 至 `main`），以 JSON Schema + Rust CLI (`design-data`) 做结构校验与快照比对。v11 因穷举组件选项组合致令牌膨胀，v12 瘦身；实行令牌 Semver（删令牌/改类型 = Major）及 `deprecated` + `renamed` + 别名弃用机制。 | S2 on `main`；v12 瘦身架构 | https://raw.githubusercontent.com/adobe/spectrum-design-data/main/README.md ; https://raw.githubusercontent.com/adobe/spectrum-design-data/main/packages/tokens/README.md | 高 |
| Shopify Polaris | `--p-` 前缀语义 CSS 变量与元数据分离（含 `description`）；代码虽在 GitHub 公开，但 `LICENSE.md` 为自定义类 MIT 协议，**限定仅用于与 Shopify 软件/服务集成的应用**，不可作独立站点通用开源套件。 | `@shopify/polaris-tokens@9.4.2` | https://raw.githubusercontent.com/Shopify/polaris/main/polaris-tokens/README.md ; https://registry.npmjs.org/@shopify/polaris-tokens/latest | 高 |
| Atlassian / GitLab Pajamas / Firefox Acorn（受限补充） | `@atlaskit/tokens@20.15.0`（Apache-2.0，`foundation.property.modifier` 语义层驱动明暗/高对比并克制组件令牌）；`@gitlab/ui@145.0.0`（MIT）；Firefox Acorn 专管浏览器产品 UI，与管官网营销的 Mozilla Protocol 分治。 | 2026-12 核验 | https://registry.npmjs.org/@atlaskit/tokens/latest ; https://registry.npmjs.org/@gitlab/ui/latest （官网 SPA/403 见 §6） | 中（npm 高 / 文档中） |

### 2.3 网页平台标准、隐私与反暗黑模式

| 标准/案例 | 规定什么 | 版本/日期 | 来源 URL | 置信度 |
|---|---|---|---|---|
| HTML `lang` / `dir`（i18n 与 Bidi） | `lang` 用 BCP 47 标签，缺省会破坏屏幕阅读器语音合成与分词（影响 WCAG 3.1.1/3.1.2）；`dir`（`ltr`/`rtl`/`auto`）设定书写方向与双向隔离。均为 Baseline 广泛可用。 | MDN Baseline（2015 起广泛支持） | https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/lang ; https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/dir | 高 |
| Core Web Vitals | 3 项指标（移动/桌面 75 分位均须达标）：**LCP ≤ 2.5s**、**INP ≤ 200ms**（2024-03 取代 FID）、**CLS ≤ 0.1**。Web 字体加载策略与大图资源会拖累 LCP 与 CLS。 | 稳定版（文档更新 2024-10-31） | https://web.dev/articles/vitals | 高 |
| CSS 用户偏好媒体查询（Media Queries L5） | 4 项均达 **MDN Baseline Widely Available**：`prefers-color-scheme`（2020-01，支持跨源嵌入 SVG 响应明暗）、`prefers-reduced-motion`（2020-01）、`prefers-contrast`（2022-05，`more`/`less`/`custom`）、**`forced-colors`**（系统高对比度激活时**浏览器在绘制阶段忽略作者 `color`/`background-color`/`border-color`/`outline-color`**，强制用系统色）。 | Baseline（2020–2022 起广泛支持） | https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-color-scheme ; https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-reduced-motion ; https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-contrast ; https://developer.mozilla.org/en-US/docs/Web/CSS/@media/forced-colors | 高 |
| Open Graph Protocol | 经 `<meta>` 声明社交分享卡，4 项必填：`og:title`、`og:type`、`og:image`、`og:url`；常用可选项含 `og:site_name`、`og:description`、`og:locale`。 | OGP 现行规范 | https://ogp.me/ | 高 |
| Web App Manifest `icons`（`maskable` / `monochrome`） | 定义 PWA / 系统桌面与任务切换器图标；`purpose: "maskable"` 要求关键图形在中心**安全区（safe zone）**内，外围可被 OS 裁切；支持 `monochrome` 单色图标；受 CSP `img-src` 约束。 | MDN Manifest Reference（W3C 原文 403） | https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/icons | 高 |
| FTC 反暗黑模式报告（*Bringing Dark Patterns to Light*） | 依《FTC 法案》第 5 条打击欺骗/不公平界面，归纳 4 大类：误导与伪装广告（含虚假倒计时）、阻挠取消订阅、隐藏条款/垃圾费用、诱导放弃隐私（含 Cookie 同意弹窗）。 | 2022-09-15 发布 | https://www.ftc.gov/news-events/news/press-releases/2022/09/ftc-report-shows-rise-sophisticated-dark-patterns-designed-trick-trap-consumers | 高 |
| EDPB Guidelines 03/2022（v2.0） | 欧盟数据保护委员会针对社交平台及隐私界面的欺骗性设计终版指南（结合 GDPR 同意要件与 ePrivacy 5(3)），明确 Overloading、Skipping、Stirring（视觉不对称诱导）、Hindering、Fickle 均使数据/Cookie 同意无效。 | Version 2.0 终版，2023-02-24 | https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-032022-deceptive-design-patterns-social-media_en | 高 |
| EU DSA 第 25 条 & ePrivacy 5(3) | **DSA (EU) 2022/2065 Art. 25** 禁止在线平台以欺骗、操纵或实质扭曲自由知情决策的方式设计界面（不对等突出选项、反复弹窗骚扰、退订难于订阅），不与 GDPR/UCPD 重复管辖；**ePrivacy 2002/58/EC Art. 5(3)** 要求非必要 Cookie 事前明确同意。 | DSA 2022/2065；ePrivacy 2002/58/EC | 次级法规库核实（EUR-Lex 202 受阻，见 §6） | 中 |
| Deceptive Patterns 分类法（`deceptive.design`） | Harry Brignull 维护的 18 类欺骗性设计目录（含 Confirmshaming、Trick wording、Visual interference、Preselection、Hard to cancel、Nagging、Fake urgency/scarcity 等）及全球执法映射。其中 Confirmshaming、Trick wording、Fake urgency 直接穿透品牌文案与视觉规范。 | 2026 在读 | https://www.deceptive.design/types | 高 |

### 2.4 开源与公益项目的可执行品牌交付

| 标准/案例 | 规定什么 | 版本/日期 | 来源 URL | 置信度 |
|---|---|---|---|---|
| `@wikimedia/codex-design-tokens` | 单包输出 CSS / Less / SCSS / ESM JS / JSON，拆出独立模式覆写文件（`mode-dark.css`、`mode-large.css`）。**npm 协议为 GPL-2.0+**，传染性限制非 GPL 下游复用。 | v2.8.0 | https://raw.githubusercontent.com/wikimedia/design-codex/main/packages/codex-design-tokens/README.md ; https://registry.npmjs.org/@wikimedia/codex-design-tokens/latest | 高 |
| `@rhds/tokens` | 输出 CSS 变量与 JS 对象，配套 **Stylelint 插件**（自动纠硬编码色值）+ **VSCode / Neovim 编辑器片段**（按 `#e00` 反查官方令牌），降低开发者用令牌的摩擦。 | v3.2.0 | https://raw.githubusercontent.com/RedHat-UX/red-hat-design-tokens/main/README.md | 高 |
| `creativecommons/vocabulary` | 将《CC Style Guide (2019)》转为共享 CSS 框架与 WordPress 主题，驱动 7+ 个下游公益站点；**许可拆分**：代码 **CC0 1.0**、normalize **MIT**、字体 **CC BY-SA 4.0 / OFL-1.1 / Apache 2.0**、Font Awesome 图标 **CC BY 4.0**，**所有 CC 徽章/标识/图片不采用 CC 许可，单列归商标政策**。 | v2.2 | https://raw.githubusercontent.com/creativecommons/vocabulary/main/README.md | 高 |
| `cncf/artwork` | Git 仓库托管全项目标识：每项目 ≥ **18 个标准变体**（PNG/SVG × horizontal/stacked/icon × color/black/white），目录按生命周期分桶（`Graduated` / `Incubating` / `Sandbox`）。 | 2026-12 在读 | https://raw.githubusercontent.com/cncf/artwork/main/README.md | 高 |
| `python/python-docs-theme` | PyPI 分发 Sphinx 主题，内置 `is_rtl` 开关支持波斯语/阿拉伯语/希伯来语；README 提出借用社区视觉即分担集体信任责任的软契约（与 GOV.UK 硬禁止形成对照）。 | Python 3.12+ / Sphinx 7.3+ | https://raw.githubusercontent.com/python/python-docs-theme/main/README.md | 高 |
| `kubernetes/website` & Docusaurus / MkDocs Material | Kubernetes 用 Hugo + Docsy + 容器镜像锁定构建并支持多语言分片（`segments=en,ko`）；Docusaurus 经 `:root` / `[data-theme='dark']` 覆写 7 档 Infima CSS 变量（官网注明单一品牌主色通常无法通吃浅暗双模，须验 WCAG AA）；MkDocs Material 经 `mkdocs.yml` + `extra.css` 覆写 `--md-primary-fg-color` 与暗色 `--md-hue`。 | Docusaurus v3.10；MkDocs Material 9.5+ | https://raw.githubusercontent.com/kubernetes/website/main/README.md ; https://docusaurus.io/docs/styling-layout ; https://squidfunk.github.io/mkdocs-material/setup/changing-the-colors/ | 高 |

---

## 3. 「谁拥有什么」四分表（32 项归属判例）

> 四分定义：
> - **品牌规则（Brand Core）**：存于 Brand Spine L0–L4，跨印刷/线下/数字/产品通用的身份规则，不含组件词。
> - **品牌↔产品接口（Interface / Web Profile）**：在 `exports_to_product` 或 `web` 媒介档案中，将品牌规则与外部标准**编译**成机器可读令牌、资产变体或伦理门禁契约。
> - **产品层规范（Product Design System / Web UI）**：产品设计系统与前端工程自治，声明 `inherits: brand-spine@x.y`。
> - **平台或法规强制（Platform / Legal Mandate）**：由 OS、浏览器或法律直接施加，品牌与产品只能登记并遵守。

| # | 具体条目 | 归属分类 | 理由 |
|---|---|---|---|
| 1 | 品牌核心色彩、色族命名、识别性面积占比与禁配规则 | **品牌规则** | 决定遮名 5 秒识别的核心要素，跨线上线下媒介有效（L2 `COL`）。 |
| 2 | 品牌展示/正文字体选型、非拉丁后备原则与开源许可要求 | **品牌规则** | 涉及跨媒介复现与授权（如 CC Vocabulary 分拆 OFL/Apache 字体许可），归 L2 `TYP` 与 L4。 |
| 3 | 标识最小尺寸、留白、单色/反白版、衍生标记与二创边界 | **品牌规则** | 锚定商标法与社区衍生体系（GOV.UK / CNCF），归 L2 `LOGO` 与实体层。 |
| 4 | 拒绝欺骗/羞辱用户的价值承诺（禁羞辱挽留或虚假紧迫） | **品牌规则** | 属 L0 `refusals` 与 L2 `VOI` 禁令，不含 UI 控件词即可约束文案与营销。 |
| 5 | 影像/插画构图光线签名、受益人尊严伦理与 AI 披露立场 | **品牌规则** | 跨年报、募资页、海报与产品空状态一律生效（L2 `IMG`）。 |
| 6 | 品牌动效性格签名与无动效时的静态表达规则 | **品牌规则** | 跨视频、展陈与网页的动效母题（L2 `MOT`），静态替代确保信息不依赖运动。 |
| 7 | 外部无障碍与合规基准登记（WCAG 2.2 AA、商标政策、例外表） | **品牌规则** | 属组织级合规承诺与例外治理裁决权，归 L4 `governance`。 |
| 8 | 品牌色阶 Option Tokens（Light/Dark 表面安全配对 + OKLCH/sRGB 双空间值） | **品牌↔产品接口** | 遵循 Wikimedia ADR 08 与 DTCG Color/Resolver：品牌提供色阶与双模锚点，供产品安全映射暗色模式。 |
| 9 | 机器可读令牌导出包（DTCG JSON / CSS Custom Properties / Stylelint 规则） | **品牌↔产品接口** | 将品牌真源编译为可直接 `npm install` 的工程契约（`@rhds/tokens`、`@primer/primitives`）。 |
| 10 | 多尺寸数字标识资产包（SVG/PNG × 横/竖/方标 × 浅/深/单色，含 GitHub README 明暗双图） | **品牌↔产品接口** | 对应 CNCF 18 变体与 GitHub `<picture>` 明暗切换，避免黑字 Logo 在暗色下隐身。 |
| 11 | `favicon`、Web App Manifest 图标与 `maskable` 安全区裁切母版 | **品牌↔产品接口** | `maskable` 安全区与 `monochrome` 变体属标识在 OS 裁切媒介的合法构图映射，须由品牌方提供母版。 |
| 12 | Open Graph 分享卡模板（`og:image` 构图、`og:site_name` 写法） | **品牌↔产品接口** | 社媒转发卡属 L3 配方，字段名由 OGP 定，视觉与站点名由品牌供给。 |
| 13 | 图标风格参数（线宽倾向、圆锐、品牌专属图形集）与 Shape Family 建议映射 | **品牌↔产品接口** | 以建议性映射导出跨媒介几何一致性（参考 Material 3 Shape 与 `05-residue-triage.md` 信号检查），禁导出组件 px 值。 |
| 14 | 反暗黑模式下游门禁契约（禁捐赠/Cookie 预勾选、同意与拒绝视觉对等、无 Confirmshaming） | **品牌↔产品接口** | 将 L0 拒绝清单转译为产品可验收红线，避免价值观在增长页被架空。 |
| 15 | 开源文档站主题预设包（Docusaurus Infima / MkDocs Material / Sphinx / Hugo CSS 覆写） | **品牌↔产品接口** | 开源与公益项目主要 Web 触点为文档站与 GitHub 主页，预设主题可助志愿者稳定复现。 |
| 16 | 令牌包与品牌资产分离式许可声明（代码 MIT/CC0 vs 标识商标保留 vs 字体 OFL） | **品牌↔产品接口** | 避开 `@wikimedia/codex-design-tokens`（GPL-2.0+）或 Polaris 排他许可，拆分代码与商标授权。 |
| 17 | Semantic/Decision 与 Component 级 UI 令牌（按钮、输入框、焦点环、禁用态、状态色） | **产品层规范** | 强耦合交互语义与组件状态（如 GOV.UK 剥离品牌后仍保留全部功能色与组件）。 |
| 18 | 组件库、交互状态（hover/active/focus/disabled）、间距/栅格/断点与 z-index | **产品层规范** | 属 UI 工程决策；混入品牌核心会触发 `validate.py` 层级污染报错。 |
| 19 | Productive 微交互动效曲线与毫秒时长表（如 70ms–240ms 展开过渡） | **产品层规范** | 按 IBM Carbon 切分，效率型微交互服务操作流畅度与帧率，归产品设计系统。 |
| 20 | 数据可视化多序列色板（分类/连续/发散色带及暗色极性反转） | **产品层规范** | 受感知色差、色盲安全与图表库制约（Carbon Data Viz），由产品层从品牌色族派生。 |
| 21 | 语义 HTML、WAI-ARIA、键盘 Tab 顺序与焦点管理（WCAG 2.4.11/2.5.7/2.5.8） | **产品层规范** | 属交互与 DOM 工程（拖拽替代、24×24px 热区、防顶栏遮挡焦点），品牌层不干预。 |
| 22 | Core Web Vitals 工程优化（LCP/INP/CLS、`font-display: swap`、懒加载与骨架屏） | **产品层规范** | 属前端性能指标；品牌提供轻量 SVG/WOFF2 子集，达标责任在产品层。 |
| 23 | 表单校验、冗余输入消除（WCAG 3.3.7）、无认知障碍认证（3.3.8）与帮助入口一致（3.2.6） | **产品层规范** | 属业务流程与交互设计，与品牌身份解耦。 |
| 24 | 页面级无障碍集成测试与 VPAT/ACR 合规报告 | **产品层规范** | USWDS 明言 *“We test our work. You need to test yours”*，令牌包不替代最终页面审计。 |
| 25 | 页面级 `<html lang>` / `dir="rtl"`、双向隔离与 CSS 逻辑属性（`margin-inline`） | **产品层规范** | 品牌定名称是否翻译、RTL 下标识不镜像；HTML 标记与逻辑布局归前端实现。 |
| 26 | 浏览器强制高对比度模式（`forced-colors: active`）接管绘制色彩 | **平台或法规强制** | OS 与浏览器在绘制阶段剥离作者配色，品牌与产品只能保证单色 SVG 与轮廓可辨。 |
| 27 | 系统级减弱动效/高对比/明暗偏好信号（`prefers-reduced-motion` / `prefers-contrast` / `prefers-color-scheme`） | **平台或法规强制** | 用户通过 OS 发出的偏好信号，前端须响应（WCAG 2.3.3/2.6.1 方向）。 |
| 28 | 光敏癫痫安全红线（WCAG 2.3.1 闪烁 ≤ 3 次/秒、2.2.2 自动运动 > 5s 可暂停） | **平台或法规强制** | WCAG Level A 不可妥协的生理安全底线（Non-Interference）。 |
| 29 | 欧盟 EAA（2019/882）、WAD / EN 301 549、美国 Section 508 与 ADA Title II 法定无障碍义务 | **平台或法规强制** | 按组织属地、规模与业务触发的公法义务。 |
| 30 | ePrivacy 5(3) + GDPR Cookie 事前同意及 EDPB 03/2022 欺骗性弹窗禁令 | **平台或法规强制** | 欧盟法域内欺骗性弹窗导致同意无效并触发罚款，不属品牌自由裁量区。 |
| 31 | EU DSA 第 25 条与美国 FTC Act 第 5 条反暗黑模式禁令 | **平台或法规强制** | 面向受管辖在线平台及商业主体的法定禁止条款；非营利站点仍受一般隐私/消费者法约束。 |
| 32 | Web 平台安全与格式约束（CSP `img-src` 拦截 Manifest 图标、HTML5/CSS 解析、OGP 字段名） | **平台或法规强制** | 浏览器与社交抓取器的硬协议约定。 |

---

## 4. 架构位置建议与边界压力测试

### 4.1 被测假设
> **原假设**：「品牌核心不含任何 UI/UX 规则；品牌只在 L4 治理里登记采用的外部标准（如 WCAG 2.2 AA）与偏离，并在『媒介档案（web）』中把品牌规则与外部标准编译成令牌与规格；品牌→产品是单向、窄接口。」

### 4.2 假设成立的部分
1. **核心不含组件/交互/布局规则在 80%+ 场景成立**：GOV.UK 允许非 `gov.uk` 站点复用全部前端代码与组件，仅剥离皇冠、GDS Transport 字体与 GOV.UK 品牌色即可脱钩。WCAG 2.2 新增 9 条交互条款全部归产品层，写入 L2 会造成层级污染。
2. **品牌不碰 Component Tokens 已有行业教训**：Adobe Spectrum v11 穷举组件组合致令牌膨胀，v12 重建瘦身；Red Hat 将 `@rhds/tokens` 与 `@rhds/elements` 分包；Wikimedia Codex 将 Component tokens 限为单点例外。
3. **在 L4 登记外部标准与偏离匹配监管现实**：美国 Section 508 锚定 WCAG 2.0 AA，欧盟法定协调标准锚定 EN 301 549 v3.2.1（WCAG 2.1 AA），前沿指向 WCAG 2.2 AA / v4.1.1，WCAG 3.0 仍未定稿。版本号锁在 L4 才可维护。

### 4.3 压力测试：6 个边界失效点与受控回流

#### 失效点 1：对比度数学无解倒逼改色——绝对单向流失效
- **问题**：WCAG 2.2 SC 1.4.3/1.4.5 虽豁免 Logotypes，但品牌主色还会用于官网标题、主行动入口、正文链接和关键图形（SC 1.4.11 要求 ≥ 3:1）。若 L2 `COL` 选了浅青 `#25c2a0` 或明黄 `#ffdd00` 作唯一主色，Web 编译层在浅底上无解：要么违规，要么私自调暗 30% 导致走样（GOV.UK 将亮黄 `#ffdd00` 锁配 `#0b0c0c`、链接色 `#1a65a6` 较品牌蓝 `#1d70b8` 调深；Docusaurus 亦注明默认主色在浅底不达标）。
- **结论**：须建**设计期可行性回流门禁（Feasibility Gate）**——L4 `accessibility_floor` 在 `validate.py` 验收阶段对 L2 `COL` 实算对比度，品牌主/辅色或其派生色阶须在浅底与深底各有 ≥ 4.5:1（文本）与 ≥ 3:1（大字/图形）配对；无解则回流修改 L2 色板。

#### 失效点 2：深色模式品牌色——单值 Hex 在现代 Web 上失真
- **问题**：调研时 `templates/brand.json` 的 `assets.colors` 仅收单值 hex（`validate.py` 硬校验 `#[0-9A-Fa-f]{6}`）。Wikimedia Codex **ADR 08** 表明，要支持暗色/高对比 Mode 而不破坏 Theme，品牌须在 Option 层提供足够宽的色阶；Docusaurus 同样指出 *"one color doesn't usually work in both light and dark mode"*。只给一个深色 hex 会导致下游各暗色界面各自 HSL 调亮、视觉碎裂。
- **结论**：不把 UI 状态色引入 L2，但 `assets.colors`（或媒介编译输出）须升级，提供最小 Option 色阶（5–9 档，OKLCH/sRGB 双标）或显式给出 Light-surface / Dark-surface 官方锚点配对。

#### 失效点 3：`forced-colors` 剥离品牌色——窄接口对图形/图标层的盲区
- **问题**：MDN `forced-colors` 说明系统高对比度在绘制阶段忽略全部作者色彩。色彩消失后，仅剩单色 `currentColor` SVG、字形、图标剪影与版式/文案维持识别；PWA `maskable` 图标也会被 OS 裁成圆/方/水滴。
- **结论**：`logos` 导出项须包含**单色 `currentColor` SVG 与 `maskable` 安全区母版**，`ICO` 品牌剪影在降级态具有保底识别价值。

#### 失效点 4：反暗黑模式从 L0 穿透 UI——纯「品牌不管 UI」架空价值观
- **问题**：捐赠页默认勾选月捐、Cookie 弹窗用品牌主色大按钮诱导「全部同意」而把「拒绝」做成低对比灰链、退订写 Confirmshaming，均为品牌语气、品牌主色与交互合谋损害公信力（FTC 2022、EDPB 03/2022、EU DSA Art. 25、deceptive.design、WCAG 3.0 草案 2.9.3）。若不对下游设伦理门禁，L0 `refusals` 会流于空谈。
- **结论**：不写具体组件规格进 L2，改建**跨层伦理穿透链**：L0 `refusals` 定价值红线 → L2 `VOI` 写纯语言禁令（禁 Confirmshaming/虚假紧迫/双重否定）→ L4 接口契约下发下游伦理门禁（禁默认预勾选、同意与拒绝路径及视觉对等、退出不难于加入）。

#### 失效点 5：`prefers-reduced-motion` 的 AA / AAA 断层
- **问题**：WCAG 2.2 中 2.3.1（≤ 3 次闪烁）与 2.2.2（> 5s 自动运动可暂停）属 Level A，但 **2.3.3 Animation from Interactions 属 Level AAA，不在 AA 范围内**。IBM Carbon Motion 也指出不能仅靠前端 `animation: none`，设计层须给静态等价表达。
- **结论**：使用动效时，L4 须显式叠加「+ WCAG 2.2 SC 2.3.3（尊重 `prefers-reduced-motion`）」，L2 `MOT` 须结构化配对静态替代规则（此前 `BS-MOT-01` 仅作可选盲区）。

#### 失效点 6：品牌↔UI「四样窄接口」宽度裁定
调研时 `templates/brand.json` 的 L2 已含 10 个域，但 `governance.exports_to_product` 仅导出 4 样（`colors`、`typefaces`、`logos`、`voice`），把已有的 `ICO`、`IMG`、`MOT`、`CMP` 一并裁掉。基于 10 个设计系统分层实证，6 项争议要素裁定如下：

| 争议要素 | 是否进接口 | 约束性质（硬规则 vs 建议性映射） | 理由 |
|---|---|---|---|
| **深色模式品牌色板 / Option 色阶** | **必须进入**（`colors` 结构化升级） | **硬规则**（色阶锚点 + 对比度达标配对） | 单值 hex 导致暗色偏色或对比度崩溃（Wikimedia ADR 08、Docusaurus）；Semantic/Component 仍归产品自治。 |
| **插画与影像规范（IMG）** | **必须进入** | **伦理/AI 披露为硬规则；视觉签名为建议性映射** | 空状态、404、引导页与募资页高频使用，不进接口会突破 NPO 伦理底线。 |
| **图标风格（ICO）** | **条件进入**（品牌专属图标与风格倾向） | **品牌专属图形为硬规则；通用 UI 图标风格为建议性映射** | 通用 UI 图标由产品选用开源图标库（如 Lucide/Codex icons），仅对齐线宽与圆锐方向。 |
| **圆角/形状语言（Shape）** | **条件进入**（须先过 L1 跨媒介检验） | **建议性映射（抽象阶梯，禁 px 组件值）** | 仅当形状性格跨 Logo/海报/插画成立时导出抽象 Shape Family（如 Material 3），禁回流 `button: 6px`。 |
| **动效签名（MOT）** | **可选进入**（仅当 L2 定义 MOT） | **闪烁上限与静态替代为硬规则；Expressive 性格为建议性映射** | 按 IBM Carbon 切分，只管 Expressive，不介入 Productive 微交互毫秒表。 |
| **数据可视化色板** | **不进品牌核心接口**（放产品扩展/媒介派生层） | **建议性派生规则**（仅给避让声明与底色族） | 多序列色差、色盲区分与暗色反转属数据工程（Carbon Data Viz）。 |

### 4.4 修正后的推荐架构位置

```text
[Brand Core (L0–L4)]
  L0 意图(含反暗黑模式 refusals) → L1 原则 → L2 要素(COL 须过明暗对比度可行性门禁; VOI 含反操弄语禁; MOT 必配静态替代)
  L4 治理(登记法定基准 vs 自选无障碍底线 WCAG 2.2 AA + 2.3.3、商标与代码分离许可、例外表)
       │
       │  ▲ 仅允许两类受控回流：(1) 建档期对比度/色盲数学不可行 → 改 L2 色板；(2) 衍生/例外高频积累 → 走 RFC
       ▼
[Web 媒介档案 / 编译层 (Medium Profile: web)]
  输入：Brand Core + 外部标准（DTCG 2025.10 JSON / CSS 变量 / OGP / Manifest maskable / 反暗黑模式验收清单）
  输出（两档接口）：
    • 硬接口 (Hard Exports)：Option 色阶与明暗锚点、字体族与开源许可、18 变体+单色/maskable 标识、VOI 语气与反操弄红线、IMG 伦理红线、反暗黑模式门禁契约
    • 建议接口 (Advisory Mappings)：Shape Family 倾向、图标风格倾向、Expressive 动效性格、文档站预设主题（Docusaurus/MkDocs/Hugo/Sphinx）
       │
       ▼ (单向只读依赖 inherits: brand-spine@x.y)
[Product Design System / Web UI (自治)]
  Semantic/Decision Tokens（含状态色、暗色/高对比模式切换）→ Component Tokens → 组件库、ARIA/键盘/聚焦、CWV、数据可视化、页面级无障碍审计
```

> 调研时对代码库的建议：`templates/brand.json` 的 `assets.colors` 若继续仅收单值 `hex`，无法无损编译支持暗色与 Display P3/OKLCH 的 DTCG 2025.10 令牌；`governance.exports_to_product` 建议从 4 项扁平数组改为 `hard`（colors-scale/typefaces/logos/voice/ethics-gate）与 `advisory`（shape/icon-style/img-style/expressive-motion）两档结构。

---

## 5. 常见陷阱（10 条，附证据）

1. **把 DTCG 2025.10 误当 W3C 正式标准且假定工具链全兼容**：DTCG 2025.10 原文声明 *“It is not a W3C Standard nor is it on the W3C Standards Track”*；Style Dictionary 官网提示 2025.10 尚在 v5 开发中（https://www.designtokens.org/TR/2025.10/format/ ；https://styledictionary.com/info/dtcg/ ）。强用新语法会卡死 Style Dictionary v4 流水线。
2. **用「WCAG 2.2 AA」掩盖交互动效减弱（AAA）与无障碍浮层陷阱**：WCAG 2.2 的 2.3.3 属 Level AAA；欧盟委员会明文否定 Accessibility Overlays 替代源码修复（https://www.w3.org/TR/WCAG22/ ；https://digital-strategy.ec.europa.eu/en/policies/web-accessibility ）。
3. **混淆代码开源许可与令牌包/商标许可**：`@wikimedia/codex-design-tokens@2.8.0` 用 **GPL-2.0+**；`@shopify/polaris-tokens@9.4.2` 限用于 Shopify 集成；`creativecommons/vocabulary` 拆分 CC0 代码 vs 商标政策保护的 Logo vs OFL/Apache/CC BY-SA 字体（https://registry.npmjs.org/@wikimedia/codex-design-tokens/latest ；https://raw.githubusercontent.com/Shopify/polaris/main/polaris-tokens/README.md ；https://raw.githubusercontent.com/creativecommons/vocabulary/main/README.md ）。
4. **只发单值主色 Hex，让下游自行调亮暗色**：Wikimedia Codex ADR 08 与 Docusaurus 均证实单一主色无法通吃浅暗双模并过 AA（https://raw.githubusercontent.com/wikimedia/design-codex/main/packages/codex-docs/docs/using-codex/adrs/08-adr-color-modes.md ；https://docusaurus.io/docs/styling-layout ）。
5. **在全局令牌包穷举组件状态令牌引发膨胀与冲突**：Adobe Spectrum v11 因此膨胀并在 v12 重建；DTCG Resolver 2025.10 §2.1 警示 `theme` 与 `brand` 同改 `color.button` 时的数组顺序依赖（https://raw.githubusercontent.com/adobe/spectrum-design-data/main/packages/tokens/README.md ；https://www.designtokens.org/TR/2025.10/resolver/ ）。
6. **把未定稿或未入公报标准当现行法定底线**：WCAG 3.0（2026-09-10 WD）仍含 `@@` 占位符；欧盟法定协调标准仍为 EN 301 549 v3.2.1；美国 Section 508 E205.4 仍引 WCAG 2.0 AA（https://www.w3.org/TR/wcag-3.0/ ；https://digital-strategy.ec.europa.eu/en/policies/web-accessibility ；https://www.access-board.gov/ict/ ）。
7. **忽视 `forced-colors`、暗色 README 与 `maskable` 裁切**：MDN `forced-colors` 确认系统高对比会忽略作者配色；Manifest `icons` 要求 `maskable` 留安全区；GitHub 暗色模式下未配 `<picture>` 或 `#gh-dark-mode-only` 的黑字 SVG 会隐身（https://developer.mozilla.org/en-US/docs/Web/CSS/@media/forced-colors ；https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/icons ；https://raw.githubusercontent.com/primer/primitives/main/README.md ）。
8. **误以为用了合规令牌包即页面无障碍合规**：USWDS 警示 *“We test our work. You need to test yours”*；键盘顺序、标题层级、焦点遮挡（2.4.11）与 `<html lang>` 仍取决于页面拼装（https://designsystem.digital.gov/documentation/accessibility/ ；https://www.w3.org/TR/WCAG22/ ）。
9. **只发 PDF 手册、不发可执行工程包**：`@rhds/tokens`（Stylelint + 编辑器片段）、`@primer/primitives`（CI 对比度检查）、`cncf/artwork`（18 变体目录）与 `kubernetes/website`（容器化 Docsy）表明，工程包才是开源志愿者不跑偏的关键（https://raw.githubusercontent.com/RedHat-UX/red-hat-design-tokens/main/README.md ；https://raw.githubusercontent.com/primer/primitives/main/README.md ；https://raw.githubusercontent.com/cncf/artwork/main/README.md ）。
10. **机械套用「品牌不管 UI」使反暗黑模式无人认领**：FTC 2022、EDPB 03/2022、deceptive.design 与 WCAG 3.0 Draft 2.9.3 均表明欺骗设计集中在羞辱文案、不对等主色高亮与隐蔽退订的交叉处（https://www.ftc.gov/news-events/news/press-releases/2022/09/ftc-report-shows-rise-sophisticated-dark-patterns-designed-trick-trap-consumers ；https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-032022-deceptive-design-patterns-social-media_en ）。

---

## 6. 未能核实 / 存疑 / 被阻挡事项

### 6.1 访问被阻挡（未绕过）
- **W3C 部分规范页（HTTP 403）**：`https://www.w3.org/TR/wai-aria-1.2/`、`https://www.w3.org/TR/wai-aria-1.3/`、`https://www.w3.org/TR/appmanifest/`、`https://www.w3.org/TR/mediaqueries-5/`、`https://www.w3.org/International/questions/qa-html-language-declarations`、`https://www.w3.org/International/articles/inline-bidi-markup/`。由 MDN 对应参考页补读，ARIA 1.2/1.3 发布态结合检索标中置信度。
- **EUR-Lex 欧盟法典原文（HTTP 202 空响应/WAF）**：`https://eur-lex.europa.eu/eli/dir/2019/882/oj`（EAA）；DSA `2022/2065` 同域未重复请求。EAA、DSA 第 25 条与 ePrivacy 5(3) 均标中置信度，法律落地前须由律师核对欧盟公报。
- **GitLab Pajamas 官网（HTTP 403）**：`https://design.gitlab.com/foundations/tokens/overview`。仅以 npm 元数据（`@gitlab/ui@145.0.0`）补充，未计入 10 个核心亲读样本。
- **Wikimedia Codex 渲染文档站（HTTP 429 Robot Policy）**：`https://doc.wikimedia.org/codex/latest/design-tokens/overview.html` 与 `style-guide/overview.html`。改读官方 GitHub 镜像 `wikimedia/design-codex` 原始 Markdown 与 ADR 08，仍为高置信度。

### 6.2 客户端渲染 SPA 空壳
- `https://m3.material.io/foundations/design-tokens/overview`：以官方 `material-components/material-web` 的 `docs/theming/README.md` 补证。
- `https://atlassian.design/foundations/design-tokens`：以 npm `@atlaskit/tokens@20.15.0` 核实版本与 Apache-2.0，层级文档结合检索标中置信度。
- `https://acorn.firefox.com/latest/acorn.html`：SPA 空壳，仅经检索确认与 Protocol 的分工，未计入核心亲读样本。

### 6.3 开放问题（待后续跟踪）
1. **EN 301 549 v4.1.1 的 OJEU 刊载状态**：检索显示 ETSI 已于 2026-09-02 发 v4.1.1，但欧盟委员会无障碍页仍列 v3.2.1 为法定协调标准；截至 2026-12 是否已入公报无法从一手确认（低置信度）。
2. **EU EAA 对非商业公益站点的国别转化差异**：各国转化指令时对「含在线捐赠的 NPO 网站」是否视作电商服务存在解释差异，无法单从技术标准判定。
3. **Style Dictionary v5 对 DTCG 2025.10（尤其是 Resolver Module）的正式发布日期**：官网仅称 `work in progress in v5`，未给日期；输出 `.resolver.json` 前须测试工具链兼容性（如 Terrazzo 或自定义脚本）。
4. **`@rhds/tokens@3.2.0` 的 npm `license` 字段缺失**：registry 返回 `license: None`，实际协议须直接核对 `RedHat-UX/red-hat-design-tokens` 仓库根目录 `LICENSE`。
