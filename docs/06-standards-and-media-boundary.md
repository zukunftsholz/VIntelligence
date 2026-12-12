# 06 · 传统出版物、Web 交互与公益合规在总架构中的位置

> 本专题基于四份一手调研：[R1 出版规范](../research/R1-publishing.md)（69 份一手源）、[R2 Web 与设计系统](../research/R2-web.md)（68 份一手源）、[R3 案例与商标政策核实](../research/R3-cases.md)（76 页 / 35 组织）、[R4 公益伦理与授权](../research/R4-ethics-license.md)（42 份一手源）。

## 1. 为什么归位比条目本身更关键

技术向与公益性项目（开源社区、基金会、公民科技、科研与公共知识 NPO）同时面对四类外部规范：
1. 传统出版与编辑规范（CMOS/AP/Google/Red Hat 文档指南、Diátaxis、W3C CLREQ、GB/T 15834 & 7714-2025、PDF/X、ICC、EPUB 3.3、PDF/UA、ISBN/ISSN/DOI、`CITATION.cff`、CRediT）
2. Web 交互与无障碍规范（WCAG 2.2 / EN 301 549 / Section 508 / EAA、DTCG 令牌、设计系统分层、Media Queries L5 `forced-colors`、OGP / `maskable`、反暗黑模式法规）
3. 公益伦理与开放授权规范（Dóchas / Bond 影像伦理、CC vs 商标切割、SIL OFL RFN、REUSE 3.3 / SPDX、C2PA 溯源、BCP 47 / CLDR）
4. 组织与工程制度（Contributor Covenant 3.0、`GOVERNANCE.md`、`SECURITY.md`、代码 LLM 提交政策、财务审计与 Form 990）

两类常见失效：
- **放得太靠里（层级污染）**：把 CMOS 1,200 页、CLREQ 330KB、WCAG 组件条款、CoC 处分阶梯或印刷出血参数抄进品牌核心，会撑破 `≤40 规则 / ≤8 不变量` 预算，品牌手册迅速过时，设计 Steward 也会越权介入工程、法务与社区纪律。
- **切得太绝对（零回流教条）**：假定品牌核心零出版/Web 约束、纯单向导出四样，会在 7 个现实撞击点上失效——对比度数学无解、暗色模式偏色、四色印刷色域失真、商业字体禁 PDF 嵌入、封面 ISSN 撞毁版式、`forced-colors` 剥离品牌色、反暗黑模式架空 L0 拒绝清单——迫使下游私自改色换字，长出影子品牌系统。

## 2. 精确落位图：四层切分 + 两条受控回流

```mermaid
flowchart TD
  subgraph CORE["① 品牌核心 Brand Spine Core (极薄真源: ≤40 规则 / ≤8 不变量)"]
    L0["L0 已确认意图与边界（可选）"]
    L1["L1 已确认原则（可选）"]
    L2["L2 要素规则卡 (受 L4 反向准入闸门卡控)\n• COL: 明暗对比度达标 + 暗底锚点 + 印刷色域/Lab(禁锁付费专色)\n• TYP: 开源可嵌入 SPDX + 非拉丁后备 + 印刷长文槽位\n• LOGO/CMP: 物理 mm + 单色 currentColor + maskable 安全区 + RTL 禁镜像 + 元信息容错\n• MOT: ≤3次/秒 + 必配静态替代\n• IMG/VOI: 尊严/真实/反操弄红线 + 跨媒介身份型编辑规则"]
    L3["L3 表达配方\n(含封面/版权页、社媒/OG、捐赠页/年报、活动、GitHub README)"]
    L4["L4 治理 (全局管辖)\n• external_standards: 有序外部标准引用栈 + 锁版本\n• deviations: 受控偏离表 + 强审降级条件\n• accessibility_floor: WCAG 2.2 AA + SC 2.3.3 AAA + PDF/UA & EPUB 前置底线\n• 四元资产许可切割: 标识(可撤销商标政策) / 内容(CC+TASL) / 字体(SPDX) / 代码令牌(OSI)\n• 机器标注引用: REUSE 3.3 / SPDX / C2PA / BCP 47 / CLDR"]
    EVIDENCE["原件、样张与实测"] --> L2 --> L3
    L0 -.-> L1
    L1 -.-> L2
    L4 -. 反向准入闸门(数学/物理/法律可行性) .-> L2
    L4 -. 版本与底线管辖 .-> L3
  end

  subgraph PROF["② 受限媒介生产档案 Media Profiles (挂载 L3+L4 · 只编译不发明)"]
    PWEB["web 档案\nDTCG/CSS 变量 · 暗色/forced-colors · OGP/maskable\n文档主题包(Docusaurus/MkDocs/Hugo/Sphinx) · 反暗黑门禁"]
    PPRI["print 档案\nPDF/X-4/6 · ICC(FOGRA51/CRPC6) · 出血 3mm · K100\nISBN/ISSN 槽位 · 第三方书封免责句"]
    PDIG["digital-pub 档案\nEPUB 3.3 + A11y 1.1 · PDF/UA-1/2 · DOI\nTASL 署名 · CRediT 14 角色 · C2PA 凭证保留"]
    PDOC["tech-docs 档案\n外部文档栈(Google/Red Hat/CMOS) · Diátaxis\nCLREQ/JLREQ · CITATION.cff"]
  end

  subgraph DOWN["③ 下游自治系统 (仅通过显式接口消费 · 反向不得回流)"]
    D1["product (UI/UX 设计系统)\nSemantic/Component 令牌 · 组件库 · ARIA/键盘/CWV\nProductive 微交互 · 数据可视化 · HTML lang/dir/BiDi"]
    D2["editorial (编辑与出版手册)\n通用语法标点 · 引注细则 · 审校流 · 术语词库 · 信息架构"]
    D3["ops (组织/工程/法务/财务制度)\nCoC(Contributor Covenant 3.0) · GOVERNANCE/SECURITY.md\n代码 LLM 政策 · GDPR 同意档案 · 印厂采购 · 审计/Form 990"]
  end

  MAND["④ 平台与法规强制 (OS/浏览器/法律直施 · 只能登记遵守)\nWCAG 2.3.1 · forced-colors · EN 301 549 / Section 508 / EAA\nGDPR/ePrivacy 5(3) · EU DSA Art.25 · FTC Act §5 · 商标法名义使用"]

  L3 --> PROF
  L4 --> PROF
  PWEB == 硬接口 + 建议映射 ==> D1
  PPRI -. 单向导出(专名/偏离/商标边界) .-> D2
  PDIG -. 单向导出 .-> D2
  PDOC -. 单向导出 .-> D2
  L4 -. 3 条窄接口(拒绝/语气/撤销权) .-> D3
  MAND -. 约束底线 .-> L4
  PROF -. 遇核心缺口只能提 RFC,禁止私自造色/换字 .-> L4
```

### 三条防污染纪律

1. **受控回流只开两道口**：建档期若 Web 对比度/暗色配对、印刷四色色域、PDF 字体嵌入权或无障碍底线在数学、物理或法律上不可解，打回修正 L2；运行期下游衍生的高频合理例外，统一记入公开例外表并通过 L4 RFC 演进。
2. **受限媒介档案只编译不发明**：媒介档案消费 L2/L3 与 L4 外部标准并编译为可执行规格，不新增未声明的品牌色、字体或价值规则。
3. **三条下游转存出口（`product` / `editorial` / `ops`）**：余料分流（`docs/05`）保留有价值的非品牌规范，按领域路由到三大下游自治系统。

## 3. 传统出版物规范体系的落位（综合 R1）

成熟组织（GOV.UK 四层、Red Hat 四层+继承 IBM Style Guide、Wikimedia 四层、CNCF 64 行 `style-guide.md` 引 CMOS 18th 并登记偏离、Google 三级参考链、The Turing Way 引 GOV.UK）均收敛为同一模式：薄核心 + 有序外部标准引用栈 + 受控偏离表 + 受限媒介视图。

| 规范族 | 代表标准与核实状态（截至 2026-12） | 落位 | 原因 |
|---|---|---|---|
| 品牌专名与跨媒介身份型文体 | 专名大小写（`K8s`/`npm`）；挂钩性格的全站 Sentence case（Red Hat）；反苦难/反贬损语气 | L2 `NAM`/`VOI`/`TYP` | 跨海报、官网、书封、文档生效；放进文档偏离表会造成海报与文档割裂。 |
| 通用编辑/文体/平易语言 | CMOS 18th (2024-09)、AP 58th、Google Dev Docs、Microsoft、Red Hat SSG、ISO 24495-1:2023、W3C COGA | L4 有序引用栈 + `downstream-editorial` | 体量庞大且随版更新；L4 排优先级顺序并用 `deviations` 表登记偏离（如 `open source` 去连字符、简体横排 `「」` 及国标强审降级条件）。 |
| 文档信息架构 | Diátaxis 四象限、Write the Docs、API/CLI/Release Notes 结构 | `downstream-editorial` | 纯文档工程，与品牌视觉与身份正交。 |
| 中文与多文种脚本排版 | W3C CLREQ (2026-11-04 Draft)、JLREQ (2020-08)、W3C Typography Index (2026-11)、GB/T 15834-2011、GB/T 15835-2011 | L4 外部引用 + `print`/`tech-docs` 档案 | 通用脚本工程规则；GB/T 9704-2012 仅限中国党政机关公文，非通用规范。 |
| 印刷色域与专色策略 | CIELAB 锚点 + 人工审定印刷映射；ICC.1:2022 (ISO 15076-1:2025)；FOGRA51/52；CGATS21_CRPC6；CxF/X-4 | L2 `COL` 准入闸门 + `print` 档案（ICC OutputIntent、K100、TAC） | 裸 CMYK 脱离 ICC 无意义；2022 Adobe 移除 Pantone 后绑定付费专色会阻塞社区；RGB 纯黑转四色黑会糊字。 |
| 字体嵌入与非拉丁族 | PDF/X (ISO 15930) 强制嵌字；SIL OFL 1.1（区分 RFN/no-RFN）；Source Han / Noto CJK | L2 `TYP` 准入闸门 + L4 `assets_license` | 核心若选禁嵌入商业字或漏 CJK/长文宋体，下游印刷与 EPUB 只能侵权或私换字体。 |
| 印前生产与封面元信息 | PDF/X-4 / PDF/X-6、GWG、出血 3mm / TrimBox、ISBN (ISO 2108，不同形态分赋)、ISSN (ISO 3297，封面右上优先) | `print` 档案 + L3 封面配方（L2 `CMP` 留容错与物理 mm 下限） | 贴边脆弱构图会被 ISSN 右上角与裁切公差破坏；第三方书封禁挂组织 Logo 属 L4 商标。 |
| 数字出版无障碍与标识 | EPUB 3.3 (W3C Rec 2026-01)、EPUB A11y 1.1 (2024-10)、PDF/UA-1/2 (ISO 14289-1/2)、DOI (ISO 26324:2022)、`CITATION.cff` v1.2、CRediT (NISO Z39.104-2022) | 前置底线入 L4 `accessibility_floor`；预检与标识符生成入 `digital-pub`/`tech-docs` 档案 | 对比度与非颜色依赖无法靠导出前加标签补救；标识符与 CRediT 14 角色由外部标准维护。 |

## 4. Web 交互与设计系统规范的落位（综合 R2）

对 10 个设计系统与 7 个开源令牌/主题包的核实表明：核心不收 UI 组件、令牌分层分权成立，品牌到产品接口采用两档契约。

### 4.1 令牌三层的所有权切分
- **Option / Global / Reference 层（品牌色阶宇宙 + 明暗表面锚点 + 品牌字族）**：归 Brand Core (`assets`) → `web` 媒介档案输出。遵循 Wikimedia Codex ADR 08，提供明暗两面可用色阶锚点，避免暗色模式偏色。
- **Semantic / Decision 层（交互态、成功/警告/错误状态色、明暗/高对比模式切换）**：归 Product Design System 自治。
- **Component / Element 层（按钮、输入框、热区、z-index）**：留在产品层，不进入品牌层（参考 Adobe Spectrum v11 膨胀教训与 Red Hat `@rhds/tokens` / `@rhds/elements` 物理分包）。

> **工具链务实说明（R2 核实）**：W3C DTCG 2025.10（Format/Color/Resolver）原文声明为 Final Community Group Report，尚非 W3C 标准轨（Standards Track），且 Style Dictionary v4 尚未完全支持 2025.10 新语法（v5 开发中）。`web` 媒介档案同时输出 CSS Custom Properties 与稳定子集 DTCG JSON，避免未成熟语法阻塞志愿者流水线。

### 4.2 品牌 → 产品的两档接口

| 档位 | 导出项 | 约束性质 | 说明 |
|---|---|---|---|
| **Hard Exports（硬接口）** | 1. 品牌 Option 色阶与浅/深底对比度达标锚点<br>2. 品牌字族、非拉丁后备与精确 SPDX 许可<br>3. 多变体标识包（含单色 `currentColor` SVG、`maskable` 安全区、GitHub 明暗双图）<br>4. 语气与反操弄语言红线（禁 Confirmshaming / 虚假紧迫）<br>5. 影像伦理与 AI 披露红线<br>6. 反暗黑模式下游门禁契约（禁隐私/捐赠默认预勾选、拒绝与同意路径/视觉对等、退出不难于加入） | 必须遵守 | 防止暗色偏色、`forced-colors` 下标识隐身，以及 L0 拒绝清单在增长页被架空。 |
| **Advisory Mappings（建议性映射）** | 1. Shape Family 形状特征（对照不同媒介实物核实，不锁组件 px 值）<br>2. 通用 UI 图标线宽/圆锐大方向（品牌专属图形另归硬接口）<br>3. Expressive 品牌动效性格（不介入 Productive 微交互毫秒表）<br>4. 开源文档站/托管页预设主题（Docusaurus / MkDocs Material / Sphinx / Hugo CSS 覆写） | 方向建议 | 兼顾开源志愿者开箱复现品牌的需求（参考 `@rhds/tokens` + Stylelint、`cncf/artwork`、`python-docs-theme`）与产品工程自由度。 |

### 4.3 法律与无障碍基准口径
- **WCAG 2.2 AA（W3C REC 2024-12）+ 显式叠加 SC 2.3.3（AAA，交互动效可关闭）**：WCAG 2.2 AA 不含 `prefers-reduced-motion`（2.3.3 属 AAA），L4 显式加注；拒绝第三方无障碍浮层（Overlays）替代源码修复（欧盟委员会明文否定）。
- **法定基准与推荐前沿分离**：截至 2026-12，美国 Section 508 仍锚定 WCAG 2.0 AA；欧盟官方公报现行推定合规协调标准仍为 EN 301 549 v3.2.1（对齐 WCAG 2.1 AA；ETSI 已发 v4.1.1 对齐 2.2 AA，待 OJEU 刊载）；WCAG 3.0 仍为 Working Draft，不作为现行合规条款引用。
- **始终归产品层**：WCAG 2.2 新增 9 条交互条款（焦点遮挡 2.4.11、拖拽替代 2.5.7、24×24px 热区 2.5.8、无障碍认证 3.3.8 等）、WAI-ARIA、Core Web Vitals（LCP/INP/CLS）、数据可视化多序列色板（含暗色反转）、页面级 `<html lang>`/`dir` 与 CSS 逻辑属性、VPAT/ACR 端到端页面审计（USWDS：*“We test our work. You need to test yours.”*）。

### 4.4 序位 3 Web 交互栈与 Figma / Stitch MCP 双向互转边界

在序位 2（附着内涵）与序位 4（权利规章）之间，跨产品 Web 场景通过 Web 交互栈（`web_interaction` + `DESIGN.md` + `tokens.dtcg.json` + 可选 `components.manifest.json`）完成从静态品牌到活体前端的翻译，同时守住 L2 品牌核心不收 UI 组件的防火墙：

1. **四重不偏离与可选协同技能**：
   - 意图（Intent）与感官（Sensory）由项目原件与人类取舍定调，优先声明式 CSS 过渡、View Transitions 与物理缓动（配对 `prefers-reduced-motion: reduce` 静态终帧）。
   - 体验基线（Experience）按需挂载 Google Chrome Modern Web Guidance (MWG)，以浏览器 Baseline `widely-available` 为下限并渐进增强，优先原生 `<dialog>`、Popover API、`<details name>` 与语义化表单。
   - 诚挚（Sincerity / 反 AI Slop）按需挂载 `Leonxlnx/taste-skill`，拒绝通用紫蓝渐变、无意义三栏图标卡片与均等机械留白；冲突裁决顺序恒为 `项目原件与人类确认 > MWG > taste-skill`，中文排版以本项目双语排印基础兜底。
2. **三重友好与双向无损互转（Human · Agent · Figma / Stitch MCP）**：
   - 单一事实源分治：`tokens.dtcg.json`（唯一数值正本）与 `DESIGN.md`（语义与 Stitch 契约正本，建议 ≤ 500 行）分离，辅以可选 `components.manifest.json` 描述 Auto Layout 盒模型、Variant 轴与语义令牌绑定。
   - 命名同构：DTCG 路径 `a.b.c` ↔ CSS `--a-b-c` ↔ Figma Variable `a/b/c`。正向转入 Figma 时生成绑定变量的原生可编辑组件，拒绝扁平图层。
   - 差量回流与分区保护：人类在 Figma 或 Stitch 修订后，仅差量拉回可互转区（Round-Trip Safe：令牌数值、明暗模式、组件变体与盒模型）并重跑 WCAG 对比度与 `spine.py diff-tokens` / `contract` 复验；平台专有区（MWG 原生 API 策略、`animation-timeline: scroll()`、印刷 `@page` 出血与 ICC、序位 4 权利规章）保持只读。

## 5. 公益伦理、四元资产授权与组织制度防火墙（综合 R4）

### 5.1 四元资产许可切割
Creative Commons FAQ 与 Legal Code §2(a)(1)/§2(b)(2) 明确警示：CC 许可不可撤销且鼓励改作，对 Logo/商标套用 CC 会削弱控权、触发裸许可并丧失商标权。同时，CC 4.0 不可撤销且不涵盖第三方肖像/人格权，与公益影像「随时撤回知情同意权」冲突。

因此 L4 `governance.assets_license` 实行四元切割，并在仓库中引用 REUSE 3.3 + SPDX（`REUSE.toml` + `LicenseRef-*`）做文件级标注：
1. **`marks`（核心标识与商标）**：保留版权，通过可撤销《商标政策》预授权（Mozilla / Wikimedia / CC / LF 范式），或采用 Debian 双标分轨（官方受限标 + 独立社区开放标）；受限主标不套用 CC BY / CC0。
2. **`content`（文档、出版物与非商标插画）**：CC-BY-4.0 等开放许可 + TASL 署名，明文排除可识别真人肖像（真人肖像保留版权以兑现撤回权）。
3. **`fonts`（品牌与非拉丁字体）**：精确 SPDX ID（区分 `OFL-1.1-RFN` 与 `OFL-1.1-no-RFN`、`Apache-2.0`，评估 RFN 对 Web 子集化改名的要求，排除非 DFSG 许可如 UFL 1.0）。
4. **`code_tokens`（令牌包、文档主题与工具代码）**：宽松 OSI 许可（MIT / Apache-2.0 / CC0），避开 GPL 传染性（如 `@wikimedia/codex-design-tokens`）或平台排他协议（如 Polaris）。

### 5.2 生成式 AI、多语言与组织制度防火墙
- **生成式 AI 三段边界与双轨资产路由**：不是禁用 DiT，而是把**核心品牌资产**与**辅助视觉资产**切分——核心主标与标准字标因依赖精确贝塞尔几何、跨尺寸与单色复现、显著性及版权/商标清查，不能被扩散模型产物染指；正式投用（`pilot/active`）时，DiT 产物及未经人类目测确认的 AI 生成矢量图不得充当商标，公益纪实照片须由真人实拍（兼顾 USCO 2025 Part 2 版权口径与真实底线），归 L4 + L2 `IMG`/`LOGO`。DiT / 文生图接口的核心主场在于**需要拟真物理感与纹理的辅助 UI 资产、材质贴图、周边 Mockup 与概念配图**（按当前 Harness 最新能力调用，不硬编码模型版本，本地落盘并标注 `ai_assisted` 与 C2PA 2.2 Content Credentials / CAWG）；几何符号/图标/`currentColor` 变体优先 LLM 手写语义 SVG（设复杂度止损线）；无文生图接口时降级为克制 SVG、排印降维或结构化 `pending_asset` 槽位与提示词卡（发布前须闭环）。贡献者能否用 LLM 写代码（Gentoo/NetBSD/Debian GR）归工程与法务制度（`downstream-ops`）。
- **多语言三拆**：图形标志（Symbol）与照片不翻译，RTL 语境下不水平镜像（Wikimedia Codex BiDi）；字标（Wordmark）与正文品牌词显式二选一——Mozilla 范式（禁译，作 Fluent Term 隔离）或 Wikimedia 范式（允许官方本地化字标并整体纳入商标保护）；语言标签与日期数字复数在 L4 引用 IETF BCP 47 与 Unicode CLDR，HTML `dir`/`<bdi>`/CSS 逻辑属性归 `downstream-product`。
- **组织制度防火墙**：`CODE_OF_CONDUCT.md`（Contributor Covenant 3.0 / UCoC / Mozilla CPG）、`GOVERNANCE.md`、`SECURITY.md`、GDPR 同意书存档与儿童保护双人监督、供应链采购、财务审计与 Form 990 全部归 `downstream-ops`。仅留三条窄接口：L0 拒绝清单不冲突；L2 `VOI` 包容性与诚实募资用语（不用「100% 直达」、数据直链公开账本）；L4 商标政策将严重违反 CoC、仇恨或欺诈列为撤销背书与分会授权的触发条件。
