# 02 · 参考案例与取舍（一手核实版）

> 本表条目经 [R3 案例核实报告](../research/R3-cases.md)（亲读 76 个网页、覆盖 35 个组织）、[R1](../research/R1-publishing.md)、[R2](../research/R2-web.md)、[R4](../research/R4-ethics-license.md) 逐条核实；无法直读原文的条目均已标明。

## 1. 核心参考案例

| 案例 | 类型 | 我们借鉴（经一手核实） | 我们拒绝 / 边界警示 |
|---|---|---|---|
| **Mozilla**（2017 Open Design；2024 JKR 重塑；Protocol vs Acorn） | 公益基金会 + 全资商业子公司 | ① 2017 开放**重塑过程**与开源字体（2024.12 由 JKR 重塑并退役 `moz://a`）；② **三层分治**：企业品牌层 vs 官网营销 DS（**Protocol**）vs 浏览器产品 UI DS（**Acorn**）；③ 商标严禁擅改，Fluent 中产品词设独立 Term 禁译 | Protocol 是营销官网 DS 而非浏览器产品 UI；Open Design 开放的是过程而非商标二创；双实体易生公益与商业混淆 |
| **Wikimedia**（2020 抵制改名；2022–23 声音标志；Codex；185 附属组织） | NPO / 全球运动 | ① 2020 社区抵制改名后董事会撤回，是品牌治理典型案例；② **基金会单一持标 + 社区共治**（重大修订三语公示 30 天、免许可 Community Logo 池、Quick License）；③ **四层分治**：Legal 视觉商标 / Codex UX（ADR 08 Theme vs Mode 令牌架构）/ MediaWiki 技术文档 / Wikipedia MoS；④ 字标允许官方本地化并整体受商标保护；⑤ 附属组织（40 Chapters / 2 Thematic / 143 User Groups）**必须签协议**防裸许可 | Codex 令牌包采用 GPL-2.0+，传染性强，不适合作为通用下游令牌包许可 |
| **Linux Foundation / CNCF / Kubernetes** | 伞状开源基金会 | ① **法律政策（LF）与视觉手册（CNCF）分层维护**；② **House of Brands**：项目入沙即移交商标并挂页脚背书，视觉 100% 独立；③ `cncf/artwork` 每项目提供 18+ 标准变体并按生命周期分目录；④ `cncf/foundation/style-guide.md` 仅 64 行引用 CMOS 18th 并登记偏离；⑤ `Certified Kubernetes` 跑通 Sonobuoy 一致性测试才授认证徽章 | CNCF 视觉指南列有**裸 CMYK**（未绑 ICC）且高饱和蓝/粉超四色色域；CNCF 毕业项目不继承父基金会视觉 |
| **OpenSSF** | 开源安全基金会 | **按阶段阶梯放开父标与命名权的实证**：Sandbox 禁挂父标 → Incubating 挂父标称 Incubating Project → Graduated 方可冠名 `OpenSSF X`；归档后仍托管商标防抢注 | — |
| **Apache (ASF)** | 开源基金会 | `Apache Foo` 强命名绑定 + 孵化期即附显式免责声明 + `Powered by Apache` 生态徽章；Apache-2.0 §6 明文排除商标授权；项目网站视觉 100% 自治 | 属「强命名、零视觉强制」，不可拿来佐证「毕业才进入视觉继承」 |
| **Debian (SPI) / Rust / Python (PSF) / Blender / OSMF** | 单旗舰开源社区（5 种商标分流范式） | ① **Debian**：**双 Logo 分轨**（Open Use Logo 开放 + Restricted Use Logo 受限）+ SPI 外部持标；② **Rust**：**剥离商标权的 CC0 非官方吉祥物 Ferris** 承接社区二创（官方 Logo 版权 CC-BY 仍受商标约束；2023 草案过严引发社区抵制、2024 回退修订可作警示）；③ **PSF**：清晰分三类（文字/原标/衍生标）且本身 **CC0 开源**的商标母本；④ **Blender**：严控主标零改形 + 另发 `Community Badges` 分流创作者；⑤ **OSMF**：基于 Wikimedia 模板本地化，§3.5 明文开放开源工具与分会 Remix，同时要求商业周边披露捐款比例、募资须许可 | PSF/Blender/OSMF 均有明确规范而非碎片化；Rust Logo 混用 CC-BY 与商标易引发社区误解 |
| **GOV.UK**（Government Design Principles / Brand Guidelines / Design System / Content Guidance） | 公共政务 | ① 原则极短（11 条）统领全局；② Brand Guidelines 直接按 `Web/App/Social/Print` 分媒介视图，Print 单独人工审定 CMYK + K100 纯黑 + 最小 10mm Logo；③ **域名硬切**：非 `gov.uk` 可复用全部前端组件，但**严禁皇冠/GDS 字体/品牌色**（另供 Generic header 剥离品牌） | 并非无品牌的纯 UI 系统，2025.6 品牌焕新直接落在 Design System 样式层 |
| **Red Hat**（Brand Standards / RHDS / PatternFly / Supplementary Style Guide） | 开源企业 | ① 四层分治 + 产品文档继承 IBM Style Guide；② 全站 Sentence case 锚定在 `Authentic` 性格；③ 核心直接选 **SIL OFL** 开源字体 + 非拉丁 `Noto Sans` + 人工审定印刷 CMYK；④ `@rhds/tokens` 与 `@rhds/elements` 物理分包，配 Stylelint 插件把令牌变成默认路径 | — |
| **GNOME / KDE** | 开源桌面社区 | HIG（应用 UX）与 Foundation 品牌商标明确分治（KDE 注明 Breeze 色板/图标可软复用于宣传） | — |
| **GitLab**（Brand / Pajamas / Handbook） | 开源企业 | 公开手册治理；价值观与新版 4 条 Operating Principles 均行为化（「What this looks like:」）；Pajamas 同站分栏承载 Brand 与 Product | 手册单页即超 100KB，体量极大 |
| **Signal / Tor / ISRG (Let's Encrypt) / EFF** | 隐私与自由公益 | ① 高安全项目商标的核心功能是**防伪与反商业捆绑**（Tor 锚定匿名防伪并豁免学术论文标题；ISRG 统一托管多项目）；② **EFF** 直接把反追踪（自托管开源字体，不连 Google Fonts）与言论自由（明文保护 `@EFF_sucks` 批评讽刺权）写进样式与商标规范 | 不可泛化为四家都用拒绝清单约束视觉 |
| **Creative Commons / OKFN / Our World in Data / The Turing Way** | 知识与公益出版 | ① **三元/四元许可切割**（CC/OKFN/OWID）：内容 CC BY 4.0 + TASL、代码 OSI、商标标识明文排除，OWID 另切第三方数据源与可视化软件；② `cc/vocabulary` 示范代码 CC0 vs 字体 OFL vs 标识商标保留的工程包拆分；③ **The Turing Way** 用开放许可 Scriberia 插画库（Zenodo DOI）+ 引用 GOV.UK 无障碍指南建立轻品牌强出版识别；④ CC 分会 Logo 须总部审批且可撤销 | CC 自身明文反对对 Logo 套用 CC 许可 |
| **Ford Foundation (Hyperakt 2023) / MSF / Greenpeace / Dóchas / Bond** | 资助与人道公益 | ① Ford 2023 由 **Hyperakt** 重塑（非 Pentagram）：资助方退后，把聚光灯让渡给受资助方，并内置品牌无障碍；② MSF/Greenpeace 联邦网络全靠**正式辖区许可协议 + 可撤销权**维系；③ Dóchas/Bond/Dignified Storytelling 将影像尊严写成可核验规则（禁俯拍、具名语境图注、随时撤回同意、匿名剥离 EXIF） | 禁止把受益人可识别肖像按不可撤销 CC 许可分发 |
| **OSI / DPGA / SFC / Mastodon / Matrix / mySociety / STA** | 技术公益前沿范式 | ① **认证徽章态**：`OSI Approved`、`DPG Standard` 9 指标合规徽章；② **纯财政托管**：SFC 替 Git 持标但绝不挂 SFC 标；③ **协议兼容性绑商标**：Matrix 2026 政策；④ **去中心化节点域名管控 + 10 工作日未复即默示拒绝**：Mastodon 2026 政策；⑤ **公益主体与商业子公司硬切割**：mySociety vs SocietyWorks；⑥ **资助方不收编项目商标**：Sovereign Tech Agency | Code for America 2023 退场 Brigade 志愿分会体系，警示分会品牌治理成本过高时的收缩风险 |
| **IBM Carbon / GitHub Primer / Material 3 / Adobe Spectrum / USWDS / Shopify Polaris** | 现代设计系统对照 | Carbon 区分 Productive/Expressive 动效；Primer 内置 9 套明暗/高对比/色盲主题 + CI 对比度测试；Material 3 将 Shape 放 System 层；USWDS 明言组件合规≠页面合规 | Spectrum v11 穷举组件令牌导致膨胀（v12 砍掉重建）；Shopify Polaris 虽在 GitHub 公开，但**许可限仅用于 Shopify 集成** |

## 2. 理论与标准基座

- **意图→原则→规则方向**：Simon Sinek（Golden Circle）、Marty Neumeier（*The Brand Gap* / *Zag*，差异化先于「更好」）、Alina Wheeler（品牌审计）、Kapferer 品牌棱镜、Dieter Rams（少而克制）。
- **外部标准栈（L4 引用，不抄进正文）**：WCAG 2.2 AA (+ SC 2.3.3 AAA)、EN 301 549 / Section 508 / EAA、DTCG 2025.10（CG Report，非标准轨）、CMOS 18th / Google / Red Hat / Diátaxis / ISO 24495-1、W3C CLREQ & JLREQ、GB/T 15834-2011 & GB/T 7714-2025、PDF/X-4/6 & ICC.1:2022 & PDF/UA-1/2、EPUB 3.3 & A11y 1.1、ISBN/ISSN/DOI/`CITATION.cff`/CRediT、REUSE 3.3 / SPDX、C2PA 2.2、IETF BCP 47 / Unicode CLDR、EDPB 03/2022 & deceptive.design、Model Trademark Guidelines（MTG）。

## 3. 从 35 个核实案例提炼的 7 条经验

1. **绝大多数技术公益组织（26 / 35，74.3%）没有独立产品 UI 设计系统**，其品牌核心基础设施就是「Logo/色字资产包 + 可执行主题/令牌 + 商标政策」。在维护 UI DS 的 9 家中，4 家分站分家、2 家同站分栏、3 家轻量合一；Brand Spine 剥离 UI 是主动的轻量化选择，并非行业铁律。
2. **伞状多项目基金会大多采用 House of Brands**（核实 9 家中 8 家）：高法律/商标托管绑定 + 零视觉强制继承；单旗舰项目才走单一主品牌。
3. **没有成熟网络对「官方分会」实行免审批衍生**（防商标法裸许可）；真正的免审批社区二创靠的是**独立社区开放标或 CC0 非官方吉祥物**。
4. **品牌规范薄、外部引用深**：高成熟度组织靠「有序外部标准引用栈 + 几十行偏离表」管住庞杂的编辑与出版细则。
5. **代码/内容开放与商标排他并行不悖**：CC、OKFN、OWID、Mozilla、Wikimedia 均采用三元或四元许可切割，不对受限主标套用 CC BY/CC0。
6. **开源品牌的可复现性靠工程包，不靠 PDF**：`@rhds/tokens` + Stylelint、`cncf/artwork` 18 变体、文档站预设主题，才是志愿者不跑偏的抓手。
7. **治理合法性决定品牌存续**：Wikimedia 2020 改名撤回、Rust 2023 草案回退、Code for America 2023 收缩分会均表明，社区品牌必须靠公开 RFC 与可追溯治理运转。
