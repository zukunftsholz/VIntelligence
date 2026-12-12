# R1 调研报告：传统出版物规范体系在品牌系统（Brand Spine）中的架构定位与边界压力测试

> **调研角色**：R1（断点接手完成）\
> **目标框架**：Brand Spine（`L0 意图 / L1 原则 / L2 要素规则 / L3 表达配方 / L4 治理` + `architecture` 实体层 + `assets` 资产层，见 [01-architecture.md](../docs/01-architecture.md)、[04-total-architecture.md](../docs/04-total-architecture.md)、[05-residue-triage.md](../docs/05-residue-triage.md)）\
> **核心问题**：传统出版物（编辑/文体、中文与多文种排版、印刷/电子书生产、学术/技术引用与署名）的规范体系，在技术向与公益性组织品牌架构中应放在哪一层、如何引用而非复制，以及「品牌核心零出版规范 + L4 登记 + 媒介档案编译」假设在何处成立、何处失效。

---

## 1. 范围与方法

### 1.1 证据来源统计（区分缓存与新增）

本报告区分**一手原文直读**、**检索摘要核验**与**访问受阻项**，不引用未亲读的标准条款号：

| 来源类别 | 数量 | 说明 |
|---|---:|---|
| **前任断点缓存（一手直读）** | **13 份** | 位于 `resume/R1/pages/`：Google Dev Docs Style Guide（主页 + Tone）、Microsoft Writing Style Guide（Welcome + Brand Voice）、Write the Docs Style Guides、Diátaxis、Red Hat Supplementary Style Guide、PlainLanguage.gov（重定向至 Digital.gov）、CMOS 首页、AP Stylebook 首页、Guardian Style Guide (A)、W3C CLREQ、W3C JLREQ，未重复拉取。 |
| **本次新增一手直读（实质文本）** | **56 份** | 涵盖 W3C（Typography Index、Language Enablement Hub、COGA、WCAG 2.2 Reading Level、EPUB 3.3、EPUB Accessibility 1.1）、Library of Congress FDD（PDF/X、PDF/UA-1）、ICC（`color.org` 规范与 CRPC6 注册表）、Fogra（FOGRA39–61 特性化数据）、Ghent Workgroup、ISBN/ISSN/DOI 官网、DAISY Consortium、CITATION.cff（官网 + GitHub README）、CRediT（NISO）、Creative Commons（CC BY 4.0 法律文本、TASL 署名指南、Policies）、Source Han Sans & Noto CJK README，以及 **9 个真实组织**的品牌/商标/设计系统/编辑文档一手页面。 |
| **本次请求但仅获空壳/登录墙** | **3 份** | `mozilla.design`（跳转至前端渲染 SPA `brand.mozilla.com/all-brands`，仅 45 字符）、`gov.uk/guidance/content-design/writing-for-gov-uk`（跳转至 `guidance.publishing.service.gov.uk/.../tone-of-voice/` 元重定向桩）、`hmgbrand.gcs.civilservice.gov.uk/the-identity-system/`（跳转至 `brand.gov.uk/login/` 登录墙）。 |
| **本次与前任遇 403/404/连接失败** | **16 处** | 含 `iso.org`（403）、`economist.com`（403）、`pdfa.org`（403）、`ox.ac.uk`（403）、`helpx.adobe.com`（403）、`w3.org/International/layout-req/`（404，已定位现行入口）、`archive.org/about/terms.php`（连接重置）等；均未绕过。 |
| **仅经检索摘要核验（原文受版权/付费墙/403 限制）** | **9 项** | ISO 24495-1:2023、GB/T 15834-2011、GB/T 15835-2011、GB/T 9704-2012、GB/T 7714-2025（国家标准全文公开系统因采标版权不提供文本阅读）、CMOS 18th 订阅正文、New Hart's Rules 2nd ed.、PDF/UA-2 (ISO 14289-2:2024) 细则、Adobe-Pantone 2022 许可变更；在发现表中标为**中**或**低**置信度。 |

**置信度标准**：
- **高**：直接读取官方文档或标准页正文，版本、日期与核心陈述均可逐字核对。
- **中**：来自官方摘要或权威二级说明（如 Library of Congress FDD、国家标准公开系统检索摘要、多家权威来源交叉印证），但标准本体受付费墙、版权或 403 阻挡未直读原文条款。
- **低**：仅获极简首页或单一二级摘要，或原站返回 403/登录墙/连接错误导致核心条款无法核验。

---

## 2. 发现表

### 2.1 编辑、文体与平易语言规范

| 标准/案例 | 规定什么 | 版本/日期 | 来源 URL | 置信度(高/中/低) |
|---|---|---|---|---|
| **Chicago Manual of Style (CMOS)** | 图书与学术出版全流程规范：Part I 稿件与出版结构/版权元数据、Part II 语法/标点/体例（含包容性语言）、Part III 文献引注（Notes-Bibliography 与 Author-Date，18 版起图书引用省略出版地，增 AI 内容引用规则）。**不含品牌语气**，属通用出版基底。 | 18th ed.（2024-09 出版）；首页直读，细则经检索核验 | https://www.chicagomanualofstyle.org/home.html （另见 CNCF 样式表外链第 18 版 Part II Ch.7：https://www.chicagomanualofstyle.org/book/ed18/part2/ch07/toc.html ） | 中 |
| **AP Stylebook** | 新闻与公关写作词典及标点、数字、数据新闻、包容性叙事、AI 与自校清单规范；官网明言无法覆盖组织专有词汇，建议在其上建立 Custom Style Guide。**不含特定品牌语气**。 | 58th ed.（双年印本，ISBN 978-0-917360-73-2；在线版持续更新） | https://www.apstylebook.com/ | 高（范围与版本）；低（条目全文付费） |
| **New Hart's Rules: The Oxford Style Guide** / **University of Oxford Style Guide** | 前者为 OUP 出版的 21 章图书编辑与排版参考书（标点、连字符、引注、索引、电子出版）；后者为牛津大学校内行政、网页与品牌一致性的简明传播指南，明言不与 OUP 出版手册竞争。牛津官网直拉遇 403。 | New Hart's Rules 2nd ed.（2014，OUP） | https://www.ox.ac.uk/public-affairs/style-guide （403 被阻挡）；OUP 目录经检索核验 | 低 |
| **The Guardian Style Guide** | 报业编辑词条 A–Z（缩写不加句点如 `IMF`/`eg`、拼写、称谓、专名大小写），强调清晰平实（引亚里士多德语）。反映媒体编辑立场，非跨行业品牌规范。 | 持续更新（A 词条更新于 2025-05-30） | https://www.theguardian.com/guardian-observer-style-guide-a | 高 |
| **The Economist Style Guide** | 媒体编辑文风与用法规范。直拉返回 403，未核验现行版具体条目。 | 未核验 | https://www.economist.com/style-guide/introduction （403 被阻挡） | 低 |
| **Google Developer Documentation Style Guide** | 面向开发者的技术文档编辑规范。**显式定义三级引用优先级**：1) 项目特定规范 → 2) 本指南 → 3) 第三方（拼写用 Merriam-Webster、非技术体例用 CMOS 17th、技术体例参考 Microsoft）。含文档级 Voice & Tone（对话感、友好、避免俚语/感叹号/过度用 `please`），限定于技术文档场景。 | 持续更新（主页 2026-10-09 UTC；Tone 页 2026-05-27 UTC） | https://developers.google.com/style ；https://developers.google.com/style/tone | 高 |
| **Microsoft Writing Style Guide** | 覆盖应用、网站、白皮书的技术写作与术语规范。**内置品牌声音（Brand Voice）**三原则（Warm and relaxed / Crisp and clear / Ready to lend a hand），区分恒定 `voice` 与随场景变化的 `tone`。 | 持续更新（Welcome 页 2025-01-08；Brand Voice 页 2022-10-18） | https://learn.microsoft.com/en-us/style-guide/welcome/ ；https://learn.microsoft.com/en-us/style-guide/brand-voice-above-all-simple-human | 高 |
| **Write the Docs — Style Guides** | 技术文档社区元指南：汇总企业/政府/开源风格指南，涵盖 API 文档、CLI、Release Notes、FAQ、Error Messages、无障碍与去偏见（如避免动物暴力习语，保留 `kill` 等精确技术术语）。不含品牌视觉，属文档工程与内容治理。 | 社区持续维护（含 2026–2027 会议信息） | https://www.writethedocs.org/guide/writing/style-guides/ | 高 |
| **Diátaxis** | 技术文档信息架构与写作方法论，按用户需求分为四象限：**Tutorials / How-to guides / Reference / Explanation**。解决写什么、怎么写、如何组织，**独立于品牌语气与视觉**。 | 持续维护（无固定版本号） | https://diataxis.fr/ | 高 |
| **Red Hat Supplementary Style Guide for Product Documentation** | 产品文档补充风格指南，**以 IBM Style Guide 为上游主规范**，形成「产品文档规范 → Red Hat 补充指南 → IBM Style Guide」三级继承链；按受众梯度调节对话度（RHEL 偏少、API 最少、云服务适度），含 AsciiDoc、无障碍、包容性语言与术语表。 | 持续更新（含 2026 更新记录） | https://redhat-documentation.github.io/supplementary-style-guide/ | 高 |
| **PlainLanguage.gov（现迁至 Digital.gov）** | 美国《2010 年平易写作法案》配套指南，涵盖原则、清晰写作、内容设计与可理解性测试。原 `plainlanguage.gov/about/definitions/` 已重定向至 Digital.gov，原站归档于 GitHub。不含品牌个性，属公共沟通底线。 | 2010 法案基准；Digital.gov 持续维护 | https://www.plainlanguage.gov/about/definitions/ （跳转至 Digital.gov Plain language guide series） | 高 |
| **ISO 24495-1:2023** | 首个平易语言国际标准（*Plain language — Part 1: Governing principles and guidelines*），以「读者能找到、理解、使用信息」为结果，提出 4 项原则（相关、易找、易懂、可用），跨语言适用。`iso.org` 返回 403，经检索摘要核验。 | 2023-06 发布 | https://www.iso.org/standard/78907.html （403 被阻挡） | 中 |
| **W3C COGA Making Content Usable** & **WCAG 2.2 SC 3.1.5 Reading Level** | W3C COGA 提供面向认知与学习障碍用户的可用内容模式（清晰用词、避免隐喻与复杂句式，作 WCAG 补充）；WCAG 2.2 SC 3.1.5（AAA 级）规定超初中阅读水平文本须配补充说明或简明版。属无障碍约束而非品牌个性。 | COGA Note: 2021-04-29；WCAG 2.2 Understanding 持续维护 | https://www.w3.org/TR/coga-usable/ ；https://www.w3.org/WAI/WCAG22/Understanding/reading-level.html | 高 |

### 2.2 中文与多文种排版规范

| 标准/案例 | 规定什么 | 版本/日期 | 来源 URL | 置信度(高/中/低) |
|---|---|---|---|---|
| **W3C CLREQ（中文排版需求）** | 描述简/繁体中文及大陆/台/港/澳/新/马区域差异在 Web 与电子书中的排版需求：横/竖排、四大基础字类（宋/楷/黑/仿宋）、引号体例（大陆横排弯引号 `“”` 先双后单、竖排直角引号；台湾先单后双 `「」`/`『』`）、中西混排间距（不超过 1/4 汉字宽且点号/夹注号紧邻处不加空）、行高与字面。属脚本与排版工程规范，非品牌规范。 | W3C Group Note Draft **2026-11-04** | https://www.w3.org/TR/clreq/ （定版快照：https://www.w3.org/TR/2026/DNOTE-clreq-20261104/ ） | 高 |
| **W3C JLREQ（日语排版需求）** | 基于 JIS X 4051（并补充未覆盖领域），规定日语在 CSS/SVG/XSL-FO/电子书中的版面设计（版面、行构成、注音 Ruby、中西混排、标题与图表配置）。 | W3C Working Group Note **2020-08-11** | https://www.w3.org/TR/jlreq/ （定版快照：https://www.w3.org/TR/2020/NOTE-jlreq-20200811/ ） | 高 |
| **W3C i18n Language Enablement（现行入口）** | 原 `w3.org/International/layout-req/` 已 404；现行双入口为 **Language Enablement Index**（按书写系统索引排版特性与规范）与 **Language Enablement Hub**（各语种任务团与浏览器支持缺口矩阵，覆盖 CLREQ/JLREQ/KLREQ/RTL/Indic 等）。 | Typography Index: W3C Group Note Draft **2026-11-25**；Hub 持续维护 | https://www.w3.org/TR/typography/ ；https://www.w3.org/International/i18n-drafts/nav/languagedev | 高 |
| **GB/T 15834-2011《标点符号用法》** | 中国推荐性国标，适用于汉语书面语及汉外混排汉语部分，规定 7 种点号与 10 种标号的名称、形式和用法（亦被 CLREQ §5.2 引用）。未直读 PDF 原文条款。 | 2011-12-30 发布，2012-06-01 实施（现行） | 国家标准全文公开系统 `openstd.samr.gov.cn`（检索摘要核验；见 CLREQ §5.2 交叉引用 https://www.w3.org/TR/clreq/ ） | 中 |
| **GB/T 15835-2011《出版物上数字用法》** | 规范中文出版物中阿拉伯数字与汉字数字的选用条件与格式。未直读原文条款。 | 2011-07-29 发布，2011-11-01 实施（现行） | 国家标准全文公开系统 `openstd.samr.gov.cn`（检索摘要核验） | 中 |
| **GB/T 7714-2025《信息与文献 参考文献著录规则》** | 规定专著、连续出版物、电子资源、预印本、数据集等参考文献的著录项目、顺序与格式（**替代 GB/T 7714-2015**）。国家标准全文公开系统因采标版权保护不提供在线全文阅读。 | **2025-12-02 发布，2026-07-01 实施**（替代 2015 版） | 国家标准全文公开系统 `openstd.samr.gov.cn`（检索摘要核验） | 中 |
| **GB/T 9704-2012《党政机关公文格式》** | 规定中国党政机关公文的版面尺寸、字体字号与版头/主体/版记格式。**严格限定于中国党政机关公文场景**，非通用企业或开源品牌规范。 | 2012-06-29 发布，2012-07-01 实施（现行） | 国家标准全文公开系统 `openstd.samr.gov.cn`（检索摘要核验） | 中 |
| **Source Han Sans / Noto CJK（开源泛 CJK 字体族）** | Adobe 与 Google 合作的泛 CJK 开源字体，**SIL Open Font License 1.1**，提供 SC/TC/HK/JP/KR 区域字形与可变字体（Variable OTC/OTF/TTF），承担跨文种后备与合法嵌入 PDF/EPUB 的基础设施角色。 | 持续发布（GitHub release） | https://raw.githubusercontent.com/adobe-fonts/source-han-sans/release/README.md ；https://raw.githubusercontent.com/notofonts/noto-cjk/main/README.md | 高 |

### 2.3 印刷、数字出版生产与开放授权规范

| 标准/案例 | 规定什么 | 版本/日期 | 来源 URL | 置信度(高/中/低) |
|---|---|---|---|---|
| **PDF/X（ISO 15930 系列）** | 印前数字图形数据交换受限 PDF 族：强制完整或子集嵌入所有字体、内嵌图像、禁止加密与传递曲线、定义出血时 **BleedBox 须位于 TrimBox 之外**、声明 OutputIntent。PDF/X-4（ISO 15930-7，PDF 1.6）支持活透明度、图层与 XMP 元数据，应用最广；PDF/X-6（ISO 15930-9:2020，PDF 2.0）新增页级 OutputIntent 与 **CxF/X-4 专色特性化数据**。 | ISO 15930-1 (2001) 至 ISO 15930-9 (2020)；LOC FDD 2024-05-08 更新 | https://www.loc.gov/preservation/digital/formats/fdd/fdd000124.shtml （`pdfa.org` 403 被阻挡） | 高（via LOC FDD）；中（ISO 原文付费） |
| **ICC 色彩管理（ICC.1 / ISO 15076-1 & iccMAX / ISO 20677）** | 规定设备色彩空间与设备无关连接空间（PCS）间转换的 Profile 格式与渲染意图。v4（ICC.1:2022 / Profile 4.4）为印刷与显示默认首选，对应 **ISO 15076-1:2025**；iccMAX（ICC.2:2023 / ISO 20677）用于光谱/特殊材质通道。 | ICC.1:2022 / ISO 15076-1:2025；ICC.2:2023 | https://www.color.org/icc_specs2/ | 高 |
| **FOGRA 特性化数据（FOGRA51/52 等）与 ISO 12647-2** | 胶印工艺控制与 CMYK↔CIELAB 特性化数据：FOGRA51（`PSO Coated v3`，含荧光增白剂 OBA 铜版纸）与 FOGRA52（`PSO Uncoated v3`）对接 ISO 12647-2:2013，替代 FOGRA39（`ISO Coated v2`）。Fogra 警示：**基于同一特性化数据的不同厂商 ICC 文件，色域映射与分色结果仍有差异**。 | FOGRA39–60 合集（2024-06-02）；FOGRA61 beta（2025-09-16） | https://fogra.org/en/downloads/work-tools/characterisation-data | 高 |
| **GRACoL / SWOP / CGATS21_CRPC6（ISO 15339-2）** | 北美胶印/多工艺参考印刷条件：Idealliance `CGATS21_CRPC6.icc`（总墨量 TAC 320%、UCR/GCR Medium、Max Black 100%）对应 ISO 15339-2 / CGATS.21-2，涵盖商业单张纸胶印与数字印刷；SWOP 针对轮转胶印出版物。 | ISO DIS 15339-2:2013 / CGATS.21-2 | https://registry.color.org/profile-registry/CGATS21_CRPC6 | 高 |
| **Ghent Workgroup (GWG) 规范** | 国际图形艺术联盟，在 ISO PDF/X 之上制定商业印刷、包装、出版的预检规则与参数集（含出血、最小分辨率、油墨覆盖等工程约束）。 | 持续维护（如 GWG-2022 套件） | https://gwg.org/subcommittees/specifications/ | 高（机构定位）；中（细则 PDF 未下载） |
| **Pantone 专色与 Adobe 2022 许可变更** | 专色（Spot Color）用于超四色 CMYK 色域或需高跨批一致性的单色油墨印刷。2022 年起 Adobe 从 Creative Cloud 移除预装 Pantone 色库，需付费订阅 **Pantone Connect** 插件，否则旧文档专色显示为黑/灰。`helpx.adobe.com` 403，经多源检索核验。 | 2022 年底生效至今 | https://helpx.adobe.com/creative-cloud/adobe-color.html （403 被阻挡，检索核验） | 中 |
| **ISBN（ISO 2108）** | 13 位（978/979 前缀，2007-01-01 起）非连续性专著商品标识符，由出版者申请，不赋予版权。**同一书的不同形态（平装、EPUB、PDF）须分别赋不同 ISBN**。 | 13 位制（2007 起现行）；官网 2026 版权 | https://www.isbn-international.org/content/what-isbn/10 | 高 |
| **ISSN（ISO 3297）** | 8 位连续出版物与持续更新资源标识符（报刊、年报、期刊、数据库、博客等），与题名绑定（题名重大变更须新号）。**纸质出版物优先印在封面右上角**，其次版权页。 | ISO 3297（现行） | https://www.issn.org/understanding-the-issn/what-is-an-issn/ | 高 |
| **EPUB 3.3（W3C Recommendation）** | 基于 HTML/CSS/SVG/MathML 与 ZIP（OCF）容器的开放数字出版物分发与交换标准，含 Packages、Content Documents、Media Overlays 等子规范。 | **W3C Recommendation 2026-01-13** | https://www.w3.org/TR/epub-33/ （快照：https://www.w3.org/TR/2026/REC-epub-33-20260113/ ） | 高 |
| **EPUB Accessibility 1.1（W3C / DAISY）** | 规定 EPUB 无障碍合规与可发现性元数据：最低须满足 WCAG 2.0 A，**强烈推荐最新 WCAG 2 AA**（提及欧盟 **Directive 2019/882 [EAA]** 与美国 Section 508）；要求包元数据声明 `a11y:certifiedBy`；DAISY 提供 `Ace by DAISY` 检查工具。 | **W3C Recommendation 2024-10-17** | https://www.w3.org/TR/epub-a11y-11/ ；https://daisy.org/activities/standards/epub/ | 高 |
| **PDF/UA-1（ISO 14289-1）与 PDF/UA-2（ISO 14289-2:2024）** | 通用无障碍 PDF 标准：真实内容须入语义结构树、装饰/分页元素标 Artifact、具逻辑阅读顺序、Unicode 映射与替代文本。Part 1 基于 PDF 1.7（ISO 32000-1）；Part 2（2024-03 发布）基于 PDF 2.0（ISO 32000-2），增强 MathML 与语义标签。 | PDF/UA-1（2014，LOC FDD 2024-05-09 更新）；PDF/UA-2（2024-03） | https://www.loc.gov/preservation/digital/formats/fdd/fdd000350.shtml （`pdfa.org` 403 被阻挡） | 高（Part 1 via LOC）；中（Part 2 检索核验） |
| **Creative Commons 出版署名（CC BY 4.0 + TASL）与商标切割** | CC BY 4.0 要求在合理范围内保留作者/版权声明、许可链接与修改说明；官方推荐 **TASL**（Title [4.0 可选、3.0 必选] / Author / Source / License）。CC Policies 明确切割：法律文本与 Deed 用 CC0、站点文章用 CC BY 4.0、代码用开源许可，但 **CC 商标与 Logo 不受 CC 许可覆盖**，修改许可文本即禁止使用 CC 品牌。 | CC BY 4.0（现行）；Policies 持续维护 | https://creativecommons.org/licenses/by/4.0/legalcode.en ；https://wiki.creativecommons.org/Recommended_practices_for_attribution ；https://creativecommons.org/policies/ | 高 |

### 2.4 学术/技术出版引用与署名标准

| 标准/案例 | 规定什么 | 版本/日期 | 来源 URL | 置信度(高/中/低) |
|---|---|---|---|---|
| **DOI（ISO 26324）** | 面向物理、数字或抽象对象的持久化可解析标识符（`prefix/suffix` 经 Handle 系统解析），跨 URL 迁移长期可溯源，由 Crossref/DataCite 等注册机构分配。 | ISO 26324（2012 发布，**2022 修订**） | https://www.doi.org/the-identifier/what-is-a-doi/ | 高 |
| **CITATION.cff（Citation File Format）** | 代码/数据集仓库根目录的 YAML 文件，声明规范引文元数据（作者、ORCID、版本、DOI、发布日），获 GitHub、Zenodo、Zotero 原生支持。 | **cff-version 1.2.0** | https://citation-file-format.github.io/ ；https://raw.githubusercontent.com/citation-file-format/citation-file-format/main/README.md | 高 |
| **CRediT（ANSI/NISO Z39.104-2022）** | 贡献者角色分类法，以 **14 种标准化角色**（Conceptualization、Data curation、Formal analysis、Funding acquisition、Investigation、Methodology、Project administration、Resources、Software、Supervision、Validation、Visualization、Writing – original draft、Writing – review & editing）透明记录研究贡献，本身以 CC BY 4.0 开放复用。 | ANSI 2022-01-14 批准，NISO **2022-02-08 发布** | https://credit.niso.org/ | 高 |

### 2.5 真实组织分层实证（9 个公开案例）

| 组织案例 | 文档架构 | 「品牌语气 vs 内容/编辑风格」分界实证 | 来源 URL | 置信度(高/中/低) |
|---|---|---|---|---|
| **1. Wikimedia** | **四层显式分治 + 互相索引**：1) 法律视觉身份与商标（Foundation Legal + Meta Brand Portal）；2) 产品 UI 设计系统（Codex）；3) 技术文档风格指南（MediaWiki）；4) 社区百科编辑手册（Wikipedia Manual of Style）。 | MediaWiki 技术文档指南开篇显式切割：**UX 界面文案归 Codex Style Guide（含 Voice & Tone：中立、第二人称 `Your` 非 `My`），百科体例归 Wikipedia MoS，自身只管技术文档**；商标归 Legal 独立管控。 | https://meta.wikimedia.org/wiki/Brand ；https://foundation.wikimedia.org/wiki/Legal:Visual_identity_guidelines ；https://doc.wikimedia.org/codex/latest/style-guide/voice-and-tone.html ；https://www.mediawiki.org/wiki/Documentation/Style_guide ；https://en.wikipedia.org/wiki/Wikipedia:Manual_of_Style | 高 |
| **2. Mozilla / MDN** | **三层分离 + 外部兜底**：1) Mozilla Brand（`brand.mozilla.com`）与 Trademark Guidelines；2) 官网营销 DS Protocol；3) MDN Web Docs 写作风格指南。 | MDN 写作指南专注开发者文档（Clear/Concise/Consistent、美式拼写、尊重第三方品牌大小写如 `npm`/`macOS`），**未覆盖的通用文体显式外链至 Microsoft Writing Style Guide 或 CMOS**，不混入营销品牌手册。 | https://www.mozilla.org/en-US/foundation/trademarks/policy/ ；https://protocol.mozilla.org/ ；https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Writing_style_guide （`mozilla.design` 跳转至 SPA `brand.mozilla.com/all-brands`） | 高（商标/Protocol/MDN）；低（新 Brand SPA） |
| **3. GOV.UK（英国政府）** | **四层分治**：1) HM Government Identity System（跨部门母品牌，需登录）；2) **GOV.UK Brand Guidelines**（按 `Web / App / Social / Print / Charts / Maps / Illustrations` 分媒介呈现色彩与排版）；3) GOV.UK Design System（网页 UI 组件）；4) GOV.UK Content & Publishing Guidance（A–Z 风格指南与写作标准）。 | 视觉品牌与内容写作分库。**Brand Guidelines 在色彩与字体下直接设 `Print` 子页**（人工审定 Print CMYK+Pantone 映射表；印刷最小尺寸 Logo 10mm / 标题 16pt / 正文 12pt），表明印刷适配属品牌资产的媒介视图，A–Z 编辑词条与语法在独立出版指导站维护。 | https://brand.design-system.service.gov.uk/ ；https://brand.design-system.service.gov.uk/colour/print/ ；https://brand.design-system.service.gov.uk/typography/print/ ；https://design-system.service.gov.uk/styles/ ；https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/style-guides/a-to-z-style-guide/ | 高（GOV.UK 四公开站）；低（HMG 登录墙） |
| **4. Red Hat** | **四层分治 + 外部上游继承**：1) Red Hat Brand Standards（品牌平台、性格、Logo、色、开源字体）；2) PatternFly（产品 UI）与 Red Hat Design System（营销网页）；3) Red Hat Supplementary Style Guide（产品文档，GitHub 公开）；4) 上游主规范 **IBM Style Guide**。 | Brand Standards 定义四大品牌性格（Open/Authentic/Helpful/Brave），并**将全站 Sentence Case 锚定在 Authentic 性格**，规定非拉丁文用 Noto Sans、主色 `#ee0000` 对应人工审定 `CMYK 0,98,85,0` / `Pantone 1788 C`；产品文档的语法、标点、代码、AsciiDoc 与受众对话度调节独立在 Supplementary Style Guide 中维护并继承 IBM Style Guide。 | https://www.redhat.com/en/about/brand/standards ；https://www.redhat.com/en/about/brand/standards/personality ；https://www.redhat.com/en/about/brand/standards/color ；https://www.redhat.com/en/about/brand/standards/typography ；https://redhat-documentation.github.io/supplementary-style-guide/ | 高 |
| **5. Linux Foundation / CNCF / Kubernetes** | **三层生态分治**：1) Linux Foundation Brand & Trademark Guidelines（一般禁止第三方书封用 LF Logo，要求印非背书声明）；2) CNCF Brand Guidelines（视觉 + 商标，写作惯例**外链**至 `cncf/foundation/style-guide.md`）；3) Kubernetes Documentation Style Guide（SIG Docs 维护）。 | **`cncf/foundation/style-guide.md`** 仅 64 行，引用 **CMOS 18th**、Merriam-Webster 与 IEEE CS Style Guide，只登记 CNCF 偏离（`open source`/`cloud native` 去连字符、`K8s` 缩写、托管项目专名大小写）。K8s 文档的 Markdown/Hugo/API 大小写归 SIG Docs，不进基金会品牌手册。 | https://www.linuxfoundation.org/brand-guidelines ；https://www.linuxfoundation.org/legal/trademark-usage ；https://www.cncf.io/brand-guidelines/ ；https://raw.githubusercontent.com/cncf/foundation/main/style-guide.md ；https://kubernetes.io/docs/contribute/style/style-guide/ | 高 |
| **6. The Turing Way** | **社区手册集中式 + 外部标准引用**：以 MyST Markdown 构建开源书，Community Handbook 设 Style Guide、Citing and Referencing、Acknowledging Contributors；Scriberia 合作插画以 Zenodo DOI + CC BY 4.0 独立归档。 | 风格指南首段声明 *“We follow the GOV.UK guidance”*；引文用集中式 `references.bib` + DOI；人物署名以 Contributors Table 与 Record of Contributions 透明归因。属轻品牌、重出版协作的公益科研范式。 | https://book.the-turing-way.org/community-handbook/style/ ；https://book.the-turing-way.org/community-handbook/style/style-citing/ ；https://book.the-turing-way.org/community-handbook/acknowledgement/ | 高 |
| **7. Our World in Data (OWID)** | **内容出版与授权强治理**（公开页侧重使命、三种出版形态及 CC BY 4.0 再出版规则；内部设计系统与编辑指南未全文公开）。 | 实行**四重许可分层**：1) 原创文章与图表为 **CC BY 4.0**（再出版须留原链与 canonical URL，不得断章取义暗示背书，实质修改须审批）；2) 第三方源数据（WHO/UN/World Bank）随原许可；3) 新版 **Grapher 可视化软件**源码可读但不再自由授权复用（早期版本属 MIT）；4) 品牌与作者归属不可篡改。 | https://ourworldindata.org/about ；https://ourworldindata.org/faqs | 高（公开政策与授权）；低（内部手册未公开） |
| **8. Open Knowledge Foundation (OKFN)** | **品牌资产包与 IP 政策分离**：Brand Resources 挂于 Newsroom 媒体资源区；IP Policy 单独发布在治理与法务页。未见公开的长篇编辑手册。 | IP Policy 做**三元法律切分**：站点内容 **CC BY 4.0**、站点源码 **MIT**、组织与项目名称/Logo（OKF/OKFN/CKAN/School of Data 等）**排除在 CC 许可之外**，另受商标治理。 | https://okfn.org/en/ip-policy/ ；https://okfn.org/en/newsroom/ | 高 |
| **9. Creative Commons (CC)** | **法律政策中心化**：Policies 页统管法律工具政策、网站政策、Trademark Policy 与分会 Logo 政策；文章与曾发布的 CC Style Guide 开源共享，商标与标识严格锁定。 | 法律文本本身献入 CC0，但 Trademark Policy 划出硬界：修改许可条款即丧失使用 CC 品牌与名称的资格。说明内容开放与商标排他并不冲突。 | https://creativecommons.org/policies/ ；https://wiki.creativecommons.org/Recommended_practices_for_attribution | 高 |

---

## 3. 「品牌 vs 出版规范」边界分析

### 3.1 三分判定法

把一条出版/编辑/生产规则放入 Brand Spine 前，用两道测试切分三类归宿（对应 [01-architecture.md](../docs/01-architecture.md) 的 `why → L1 → L0` 追溯链及 `≤ 40 条规则 / ≤ 8 条不变量` 预算）：

1. **品牌决策（核心 `L0–L2`）**：同时满足——(a) 去掉会损失品牌识别度或违背 L0 信念/拒绝清单；(b) **跨媒介普遍成立**（海报、官网、文档、纸书、演讲皆然）；(c) 存在其他合理但气质不同的替代方案（属价值取舍，非行业协议）。
2. **出版/编辑/生产惯例（外部引用 `L4` + 媒介生产档案 / 下游编辑转存）**：满足任一——(a) 属国家、国际或行业通用语法、标点、引注、编目或印刷协议；(b) 换一家价值观不同的机构同样遵守；(c) 仅适用于单一文档形态或出版供应链。
3. **两者交界（双向接口 / 准入闸门）**：表面是出版或工艺要求，但会**反向决定品牌核心能否成立**，或核心选型直接导致下游出版物违法、不可印或不可读。须在核心设**准入约束（Admission Gate）**或在 L3/L4 建显式接口。

### 3.2 边界判例表（20 条）

| # | 具体条目 / 争议点 | 归属 | 裁决依据 | 建议落位与动作 | 一手例证 |
|---|---|---|---|---|---|
| 1 | 英文标题用 **Sentence case** 还是 Title Case | **交界接口**（通常外部；挂钩人格则进核心） | 传统属 CMOS/AP 编辑惯例；若锚定为「平等对话」的品牌性格，则具跨媒介身份意义。 | 默认归 L4 外部规范；若追溯到 L0 个性轴且跨海报/网页/书封生效，升格为 L2 `VOI` 或 `TYP`。 | Red Hat Brand Standards 将 Sentence Case 锚定在 Authentic 性格（`redhat.com/.../typography`） |
| 2 | 特定领域核心词连字符（如 `open source`、`cloud native`） | **交界接口** | 通用词连字符归字典/CMOS；核心理念术语拼法承载品牌立场。 | 通用连字符归 L4；≤ 10 个核心词进 L2 `NAM`/`VOI` 或 L4 偏离表。 | CNCF `style-guide.md` 声明偏离 CMOS 18th 与 Merriam-Webster |
| 3 | 品牌与项目专名大小写（`K8s` 非 `K8S`、`npm`、`macOS`） | **品牌决策（核心）** | 关乎名称识别与商标一致，不可被通用首字母大写规则覆盖。 | 归 L2 `NAM`，单向导出给文档风格指南。 | MDN Writing Style Guide；CNCF `style-guide.md` |
| 4 | 公益/技术写作禁用苦难叙事、恐吓营销、暗黑话术 | **品牌决策（核心）** | 源自 L0 `refusals` 与伦理立场，跨募资、年报、社媒、文档全程生效。 | 归 L0 `refusals` + L2 `VOI`（配正反句子对）。 | `04-total-architecture.md` §5.2；Google Style Guide 禁用居高临下词（如 `simply`/`it's easy`） |
| 5 | 标点基本用法（逗号、顿号、分号、破折号、省略号六点） | **外部引用** | 汉语公共书面规范，抄入 L2 会撑破 40 条规则预算。 | L4 登记 `GB/T 15834-2011`（简体）或对应区域标准，不进 L2。 | W3C CLREQ §5.1–5.4 引用 GB/T 15834-2011 与台湾教育部手册 |
| 6 | 中文横排用弯引号 `“”` 还是直角引号 `「」` | **交界接口** | 大陆国标（GB/T 15834）横排为 `“”`，台湾为 `「」`；不少大陆技术/独立出版社区以 `「」` 塑造排版气质，但涉正规书号出版时可能被审校要求改回。 | 随地区习惯则归本地化/媒介档案；若有意在简体横排统一用 `「」`，记入 **L4 偏离表**并附大陆国标强审时的降级例外。 | W3C CLREQ §5.2 记录大陆与台湾引号体例差异 |
| 7 | 中西文混排间距（1/4 汉字宽还是西文空格） | **外部引用** | 属脚本排版工艺（CLREQ §6.3），由引擎/CSS/InDesign 控制。 | L4 引用 W3C CLREQ；具体实现（如 CSS `text-autospace` vs 手动空格）写进文档/网页媒介档案。 | W3C CLREQ 水平混排规则（不超 1/4 em，标点邻接不加空） |
| 8 | 品牌正文字体许可与嵌入权（SIL OFL vs 商业桌面授权） | **交界接口（反向约束核心）** | PDF/X（ISO 15930）强制嵌字，EPUB 3.3 需分发字体；闭源商业字体许可墙会阻塞社区出版。 | 作为 **L2 `TYP` 准入约束**与 L4 `assets_license` 检查项。 | LOC `fdd000124`；Red Hat 用 SIL OFL 开源字体；Source Han Sans（SIL OFL 1.1） |
| 9 | 印刷长文衬线/宋体与非拉丁文后备字体（CJK/RTL） | **交界接口（反向约束核心）** | 纯屏幕无衬线在纸书长文易疲劳（CLREQ §3.1.1），缺 CJK 字形会导致各分会私选字体。 | L2 `TYP` 须同时锁定拉丁+非拉丁主/后备族及印刷长文衬线/宋体槽位。 | Red Hat Brand Standards 指定非拉丁用 Noto Sans；CLREQ §3.1.1 四大书体分工 |
| 10 | 品牌主色印刷色域可达性与专色策略（CMYK / CIELAB / Pantone） | **交界接口（反向约束核心）** | 超 CMYK 色域的荧光 sRGB 四色印必失真；依赖 Pantone Connect 给社区设付费墙；自动转换无法保色准。 | **L2 `COL` 准入闸门**：经印刷色域检验，给 Lab 锚点与人工审定印刷映射；**印刷媒介档案**绑具体 ICC（FOGRA51/CRPC6）与 ΔE 容差。 | GOV.UK Print Palette 与 Red Hat 人工审定印刷映射；CNCF 高饱和蓝/粉与 Adobe 2022 Pantone 变更 |
| 11 | 印刷正文纯黑 `K100` vs 大面积底色四色黑（Rich Black） | **外部引用（媒介工艺）** | 物理套印误差致四色黑小字发虚，属印刷工艺常识。 | 归**印刷媒介档案**（含总墨量上限 TAC 如 320%），不进 L2。 | GOV.UK Print Palette（`Black 0/0/0/100`）；CGATS21_CRPC6（TAC 320%） |
| 12 | 出血（Bleed 3mm / 0.125in）、裁切框（TrimBox）与装订边距 | **外部引用（媒介工艺）** | 印后裁切物理公差与 ISO 15930 协议要求。 | 归**印刷媒介档案**（引 PDF/X-4/6 与 GWG 预检规格）。 | LOC `fdd000124`（BleedBox 须在 TrimBox 外） |
| 13 | 封面 ISSN/ISBN/条码静音区与品牌签名避让 | **交界接口** | ISSN 优先占封面右上角（ISO 3297）、条码占封底静音区；贴边构图会被法定元信息破坏。 | L2 `CMP`/`LOGO` 须含物理最小尺寸（mm）与容错边界；**L3 封面配方**编排签名区与元信息槽位。 | `issn.org` 封面右上角规则；GOV.UK Print 最小尺寸（Logo 10mm / 正文 12pt） |
| 14 | 第三方书籍/报告封面能否印组织 Logo 与免责声明 | **品牌决策 + L4 治理** | 商标法下指称使用与官方背书误认的红线，对应实体关系。 | 归 **L4 `trademark`** + `architecture.entities`，出版档案附标准非背书免责句模板。 | Linux Foundation Brand Guidelines 一般禁止第三方书封用 Logo 并提供免责句 |
| 15 | 参考文献著录格式（GB/T 7714-2025 vs CMOS vs APA vs BibTeX） | **外部引用** | 学术与出版互操作格式，随标准版本演进。 | L4 按语种/领域登记引注标准与版本；具体模板与 BibTeX 规范归档案或下游编辑指南。 | The Turing Way `style-citing`（BibTeX + DOI）；GB/T 7714-2025 |
| 16 | 持久化标识符（ISBN / ISSN / DOI）与软件引用文件（`CITATION.cff`） | **外部引用（出版元数据协议）** | 供应链、图书馆、学术索引与 GitHub/Zenodo 协议；同书不同形态分赋 ISBN。 | L4 登记出版物标识符策略；生成与嵌入流程归数字/纸质出版与代码仓库档案。 | `isbn-international.org`；`doi.org`；`citation-file-format.github.io` |
| 17 | 作者与贡献者角色归因（CRediT 14 角色） | **外部引用**（呼应 L0 开放信念） | 标准化贡献分类法（ANSI/NISO Z39.104-2022），角色定义由外部维护。 | L0 可表达公平认可信念，14 种角色清单不抄入核心，归 L4 引用与出版档案。 | `credit.niso.org`；The Turing Way `acknowledgement` |
| 18 | 出版物开放许可（CC BY 4.0 + TASL 署名）与商标隔离 | **交界接口（L4 硬边界）** | 内容可开放再出版，但商标若不切割会导致稀释或冒用。 | **L4 `assets_license` + `trademark`** 做内容/代码/商标三元切割；TASL 句式入出版档案。 | Creative Commons Policies；OKFN IP Policy；OWID FAQs |
| 19 | 文档信息架构（Diátaxis 四象限、API/CLI/Release Notes 结构） | **外部引用（下游文档工程）** | 服务用户任务效率与文档维护，与品牌身份正交。 | 不进品牌核心；L4 仅作推荐参考，规则**下游转存**至技术文档团队。 | `diataxis.fr`；Write the Docs；Kubernetes SIG Docs Style Guide |
| 20 | 出版物无障碍底线（PDF/UA-1/2、EPUB Accessibility 1.1、对比度、平易语言） | **交界接口（L4 底线反向约束 L2）** | 标签树/Artifact/包元数据属导出工艺，但对比度、字体 Unicode 映射、非颜色依赖与语言清晰度反向制约 L2，且具欧美法强制力（EU EAA / US Section 508）。 | **全局底线归 L4 `accessibility_floor`（卡控 L2 准入）**；标签化与 PAC/Ace 预检归**数字出版档案**。 | W3C EPUB Accessibility 1.1（引 EU Directive 2019/882）；LOC `fdd000350`（PDF/UA-1）；ISO 24495-1 |

---

## 4. 架构位置建议与边界压力测试

### 4.1 对原假设的压力测试

> **待测假设**：「品牌核心不包含任何出版规范；品牌只在 L4 治理中登记『采用哪些外部标准及版本、有何偏离』，并在新增的『媒介档案』里按媒介（印刷/网页/文档/社媒/活动）把品牌规则与外部标准编译成可执行规格。」

**研究者判断**：该假设防层级污染、以引用代复制的主轴约 **75% 成立**，与 9 家真实组织的公开实践一致；但「品牌核心零出版约束、纯单向下游编译」存在 **6 处边界失效点**，落地到首本年报、白皮书、纸书或跨语种电子书时会触发规则失灵或层级倒灌。

#### 成立之处（证据支撑）
1. **防止规范体积失控**：CMOS 18th 约 1,200 页、W3C CLREQ 超 33 万字节、JLREQ 超 95 万字节、Red Hat 补充指南超 47 万字节、GOV.UK A–Z 超 6.9 万字节。外置为 L4 引用才能守住 `≤ 40 条规则 / ≤ 8 条不变量` 预算。
2. **契合成熟组织分层**：Google（项目 → Google 指南 → Merriam-Webster/CMOS 17/Microsoft）、Red Hat（产品 → 补充指南 → IBM Style Guide，与 Brand Standards 分离）、CNCF（Brand Guidelines 外链 64 行 `style-guide.md` 登记 CMOS 18th 偏离）、Wikimedia（四层分治）、GOV.UK（Brand Guidelines 内按 `Web/App/Social/Print` 分视图，A–Z 写作标准独立建站）均印证此方向。
3. **隔离外部标准版本漂移**：GB/T 7714 于 2025-12-02 升 2025 版（2026-07-01 实施）、EPUB 3.3 于 2026-01-13 更新、PDF/UA-2 于 2024 年发布、ICC.1:2022 于 2025 年映射为 ISO 15076-1:2025。集中登记于 L4 便于定期复核升级，避免频繁改核心大版本。

#### 失效之处（6 个边界击穿点）

1. **失效点一 · 字体选择与许可的反向约束**
   - **反例**：PDF/X（ISO 15930）强制嵌字（`LOC fdd000124`）；EPUB 3.3 须分发内嵌字体；中文纸书长文需宋体/衬线体且存在区域字形差异（W3C CLREQ §1.2、§3.1.1）。
   - **原因**：若 L2 `TYP` 选了禁 PDF 嵌入的商业字，或漏了非拉丁等价族与长文衬线槽位，下游印刷/电子书档案只能侵权或私换字体。Red Hat 因此在 **Brand Standards 核心层**直接选 SIL OFL 开源字并指定非拉丁用 `Noto Sans`。
   - **修正**：L2 `TYP` 内置出版准入约束（开源可嵌入许可 + 非拉丁后备族 + 印刷长文衬线/宋体槽位）。

2. **失效点二 · 印刷色域物理边界与专色锁死**
   - **反例**：CNCF 主色 `#0086FF`、辅色 `#D62293` 超标准四色胶印色域（FOGRA51 / CGATS21_CRPC6）；Fogra 声明同特性化数据下不同厂商 ICC 分色仍有差异；2022 年底 Adobe 移除预装 Pantone 后，专有专色给社区制造付费墙。
   - **原因**：L2 `COL` 不经印刷色域校核就定死不可印主色，下游靠 ICC 无法还原；自动转换还会把 `#000000` 正文转四色黑糊字。GOV.UK（`colour/print/`）与 Red Hat（`color`）均在品牌层人工审定印刷映射。
   - **修正**：L2 `COL` 选色须过印刷色域检验（给 Lab 锚点或人工审定映射），禁锁付费专色；印刷档案负责具体 ICC OutputIntent 与 `K100`/Rich Black 工艺。

3. **失效点三 · 身份承载型编辑规则不能全部外包**
   - **反例**：Red Hat 将全站 **Sentence case** 绑在 `Authentic` 性格上；CNCF 将 `open source`/`cloud native` 去连字符升为立场；部分大陆技术与独立出版社区在简体横排用直角引号 `「」` 塑造视觉气质。
   - **原因**：若把这类跨海报、官网与书封的规则藏进 L4 出版偏离表，海报和官网设计师不会翻查，造成口径割裂。
   - **修正**：跨媒介且可追到 L0 信念/性格的编辑决策留 L2 `VOI`/`NAM`/`TYP`；仅限文档/出版物一致性的偏离留 L4 偏离表（含遇强审出版物时的降级条件）。

4. **失效点四 · 封面法定元信息与物理公差对 L2 `CMP` 的反噬**
   - **反例**：ISO 3297 规定纸质连续出版物 ISSN **优先放封面右上角**；ISBN 条码占封底静音区；裁切出血公差与书脊厚度变化会破坏贴边微距构图；第三方出版物还须留商标非背书声明位置（Linux Foundation）。
   - **原因**：未经出版测试的贴边签名构图会在纸质封面上与 ISSN/出血正面冲突。
   - **修正**：L2 `LOGO`/`CMP` 规定物理最小尺寸（如 GOV.UK `logo: 10mm`）与容错边界；L3 封面配方显式编排签名区与元信息槽位。

5. **失效点五 · 无障碍 PDF / EPUB 底线的法律刚性与视觉反噬**
   - **反例**：EPUB Accessibility 1.1（W3C Rec 2024-10-17）对标 WCAG 2 AA 并引用欧盟 EAA（Directive 2019/882）与美国 Section 508；PDF/UA-1/2（ISO 14289-1/2）要求语义标签树、Artifact 标注、对比度、非颜色依赖与 Unicode 映射；ISO 24495-1 与 W3C COGA 要求平易语言。
   - **原因**：主配对对比度不达标、图表纯靠颜色区分或字体缺 Unicode 映射，均无法在导出阶段靠参数补救。
   - **修正**：L4 `accessibility_floor` 扩展覆盖出版无障碍前置底线并反向卡控 L2；标签化与 PAC/veraPDF/Ace 预检留媒介档案。

6. **失效点六 · 无优先级外部标准列表与「影子品牌系统」风险**
   - **反例**：并行引用 CMOS 18th、Microsoft Style Guide、GB/T 15834、CLREQ 必然局部冲突；无裁决顺序会引发内耗（Google、Red Hat、MDN 均显式给出 Precedence Hierarchy）。若媒介档案无边界约束，不断塞入新辅色、新字体、新口号，就会长出违反 `04-total-architecture.md` 的影子品牌系统。
   - **修正**：L4 维护**有序引用优先级栈（Precedence Stack）**；媒介档案定性为 L3 的**受限生产规格**（只读 L2/L4 + 填协议参数，严禁自创品牌元素，缺口走 L4 RFC 回流）。

---

### 4.2 修正后的 Brand Spine 架构落位方案

在保持五层骨架（`L0–L4`）与 `≤ 40 规则 / ≤ 8 不变量` 预算前提下，建议做以下四处调整：

```mermaid
flowchart TD
  subgraph CORE["Brand Spine 核心（保持极薄：≤40 规则 / ≤8 不变量）"]
    L0["L0 意图：信念 / 拒绝清单 / 个性轴"]
    L1["L1 原则"]
    L2["L2 要素规则卡（含 4 项出版反向准入闸门）\n• COL：印刷色域校核 + Lab 锚点，不锁付费专色\n• TYP：可嵌入开源许可 + 非拉丁族 + 长文衬线槽位\n• VOI/NAM：仅收跨媒介身份型语言与专名规则\n• LOGO/CMP：含物理 mm 最小尺寸与元信息容错"]
    L3["L3 表达配方：媒介组合（含出版物封面/版权页配方）"]
    L4["L4 治理（全局管辖）\n• external_standards[]：有序引用优先级栈 + 锁定版本\n• deviations[]：受控偏离表（含降级条件）\n• accessibility_floor：扩展至 PDF/UA & EPUB A11y 前置底线\n• licensing_split：内容(CC) / 代码(OSI) / 商标 三元切割"]
    L0 --> L1 --> L2 --> L3
    L4 -.反向准入卡控.-> L2
    L4 -.版本与底线管辖.-> L3
  end

  subgraph PROF["受限媒介生产档案（挂载于 L3 / 资产编译层，禁止发明新品牌规则）"]
    MP1["Print 档案：PDF/X-4/6 · ICC(FOGRA51/CRPC6) · 出血3mm · K100 · ISBN/ISSN"]
    MP2["Digital Pub 档案：EPUB 3.3 + A11y 1.1 · PDF/UA-2 · DOI · TASL/CRediT 版权页"]
    MP3["Tech Docs 档案：Diátaxis · 外部文档指南栈 · CLREQ/JLREQ · CITATION.cff"]
  end

  subgraph DOWN["下游独立系统（按 docs/05 余料转存 park，不进 Brand Spine）"]
    D1["product：UI/UX 设计系统"]
    D2["editorial（建议新增转存桶）：编辑手册 / 审校流程 / 引注细节 / 术语词库"]
    D3["ops：法务 / 印厂采购 / 发行供应链"]
  end

  L3 --> MP1
  L3 --> MP2
  L3 --> MP3
  L4 --> MP1
  L4 --> MP2
  L4 --> MP3
  L2 -.单向导出(色/字/标/语气).-> D1
  L4 -.单向导出(偏离表/专名/商标边界).-> D2
  MP1 -.遇核心缺口只能提 RFC.-> L4
  MP2 -.遇核心缺口只能提 RFC.-> L4
```

**对 Brand Spine 文档的最小增量建议**：
1. **`docs/01-architecture.md`**：在 L2 `COL`/`TYP`/`LOGO`/`CMP` 必答表补入 4 项出版准入核对；在 L4 补入 `external_standards`（有序引用栈）与 `deviations`（受控偏离表），并将 `accessibility_floor` 扩展至出版物前置约束。
2. **`docs/04-total-architecture.md`**：将媒介生产档案纳入维度二下游编译层，明确「只编译不发明」红线。
3. **`docs/05-residue-triage.md`**：在 `park --to product|ops` 旁增设 `--to editorial`，承接剥离出的语法、标点、引注、Diátaxis 与排版细则。

---

## 5. 常见陷阱（10 条，带一手证据）

1. **裸 CMYK 陷阱（缺 ICC OutputIntent）**：仅写「CMYK 80/44/0/0」而不注明纸张与 ICC（FOGRA51 / CRPC6 / FOGRA52）。CNCF Brand Guidelines（`cncf.io/brand-guidelines/`）即仅列裸 CMYK；Fogra 指出同特性化数据下不同厂商 ICC 分色结果仍有差异（`fogra.org/.../characterisation-data`）。
2. **专有专色锁死（Pantone 付费墙）**：把印刷身份绑在 Pantone 编号上。2022 年起 Adobe 从 Creative Cloud 移除预装 Pantone 色库，需付费订阅 Pantone Connect 否则变黑/灰；开源与公益项目宜以 CIELAB + 开放 ICC（`CGATS21_CRPC6.icc`、FOGRA51）或 PDF/X-6 CxF/X-4 为基准。
3. **商业字体导致 PDF/X 嵌字侵权或跨语种缺字**：PDF/X（ISO 15930）强制嵌字（`loc.gov/.../fdd000124.shtml`）；Red Hat 因此采用 SIL OFL 开源字体并指定非拉丁文用 Noto Sans（`redhat.com/.../typography`）。
4. **把 CC BY 内容许可误盖到商标与 Logo 上**：OKFN IP Policy（`okfn.org/en/ip-policy/`）、Creative Commons Policies（`creativecommons.org/policies/`）与 Wikimedia Legal 均做内容（CC BY）/ 代码（MIT 等）/ 商标（除外另行政策）三元切割；OWID FAQs（`ourworldindata.org/faqs`）还另切第三方数据源与 Grapher 软件许可。
5. **把出版手册抄进品牌核心致超预算且静默过时**：Google Dev Docs Style Guide 至 2026-10 仍引用 CMOS 17th（CMOS 18th 已于 2024-09 出版、CNCF 已链向 18th）；GB/T 7714 已于 2025-12-02 发 2025 版替代 2015 版。外置引用加版本登记更可控。
6. **多标准并行却无冲突优先级**：Google（项目 → Google → 第三方按题型分流）、Red Hat（产品 → 补充指南 → IBM Style Guide）、MDN（MDN → Microsoft/CMOS）均明确顺序优先级链。
7. **纯黑 `#000000` 自动转四色黑糊字 + 满版构图无出血容错**：小号正文用 RGB 黑自动转 CMYK，四色套印微偏会导致重影；封面关键图形紧贴裁切线，裁偏 1 mm 就可能受损。GOV.UK Print Palette 将印刷黑定为单色黑 `CMYK 0 0 0 100`（`brand.design-system.service.gov.uk/colour/print/`）；LOC PDF/X 强调 BleedBox 须在 TrimBox 外（`fdd000124.shtml`）。
8. **把无障碍出版（PDF/UA & EPUB A11y）当导出前一键选项**：EPUB Accessibility 1.1 引用欧盟 Directive 2019/882（EAA）与美国 Section 508（`w3.org/TR/epub-a11y-11/`）；PDF/UA-1/2 要求真实内容语义标签化与装饰物标 Artifact（`loc.gov/.../fdd000350.shtml`），对比度与结构须前置规划。
9. **混淆 ISBN / ISSN / DOI / `CITATION.cff` 或跨形态复用 ISBN**：国际 ISBN 机构规定不同形态（平装/EPUB/PDF）须分赋 ISBN（`isbn-international.org/content/what-isbn/10`）；ISSN 面向连续资源并优先印于封面右上角（`issn.org/.../what-is-an-issn/`）；`CITATION.cff` 补齐软件/数据集引文缺口（`citation-file-format.github.io/`）。
10. **文档风格指南或媒介档案演变为第二品牌系统**：Wikimedia 区分 Codex（UI/UX 语态）、MediaWiki（技术文档）、Wikipedia MoS 与 Legal（商标）；Red Hat 将品牌性格锁在 Brand Standards，文档指南仅微调对话度。

---

## 6. 未能核实 / 存疑 / 被阻挡事项

以下 URL 或标准遇到阻挡、付费墙、版权限制、404 或动态渲染空壳，未做绕过，如实留档：

| 目标项 / URL | 状况 | 影响与处理 |
|---|---|---|
| `https://www.iso.org/standard/78907.html`（ISO 24495-1:2023）及 ISO 15930 / 14289 / 12647 / 15076 原文 | HTTP 403 + 正文收费 | ISO 24495-1:2023 标中置信度（前任检索摘要）；ISO 15930 与 14289-1 由美国国会图书馆 FDD 公开文档佐证；ISO 15076-1:2025 由 ICC 官网一手页佐证；未引付费条款号。 |
| `https://pdfa.org/resource/iso-15930-pdfx/`、`https://pdfa.org/resource/iso-14289-pdfua/` | HTTP 403 | PDF/X 与 PDF/UA-1 由 LOC FDD 补证；PDF/UA-2（ISO 14289-2:2024）由 LOC FDD 互链 + 检索摘要核验，标中置信度。 |
| `https://www.economist.com/style-guide/introduction` | HTTP 403（前任记录） | 标低置信度，未展开条目细节。 |
| `https://www.ox.ac.uk/public-affairs/style-guide` 及 *New Hart's Rules*（2nd ed., 2014） | HTTP 403；图书版权限制 | 标低置信度，仅留定位说明。 |
| `https://helpx.adobe.com/creative-cloud/adobe-color.html` | HTTP 403 | Adobe 2022 移除 Pantone 色库经多家行业媒体检索交叉核验，标中置信度。 |
| `https://hmgbrand.gcs.civilservice.gov.uk/the-identity-system/` | 跳转 `brand.gov.uk/login/` 登录墙 | 确认 HMG 母品牌需登录；GOV.UK 案例由四个公开政府站一手核验。 |
| `https://mozilla.design/` → `https://brand.mozilla.com/all-brands` | 纯前端 SPA（静态拉取 45 字符） | Mozilla 案例由 Trademark Policy、Protocol 与 MDN 一手全文支撑；新 Brand Portal 未直读。 |
| `https://www.gov.uk/guidance/content-design/writing-for-gov-uk` → `https://guidance.publishing.service.gov.uk/writing-to-gov-uk-standards/tone-of-voice/` | 仅返元重定向桩（55 字符） | 已直读同站 A–Z 风格指南与 Style Guides 主页；Tone of Voice 全文未直读。 |
| `https://archive.org/about/terms.php`（Internet Archive） | TLS/底层连接关闭 | 未重试或绕过，案例池采用已核实的 9 个组织。 |
| `https://www.w3.org/International/layout-req/`、`https://www.w3.org/International/language-enablement/`、`https://www.chicagomanualofstyle.org/help-tools/what-is-new.html`、`https://okfn.org/brand-guidelines/`、`https://ourworldindata.org/how-to-republish-our-work`、`https://creativecommons.org/2019/10/30/we-created-a-cc-style-guide-its-yours-to-remix/` | HTTP 404 | W3C i18n 现行入口从 `w3.org/TR/typography/` 核实为 `https://www.w3.org/International/i18n-drafts/nav/languagedev`；OKFN 品牌入口核实为 `https://okfn.org/en/newsroom/#resources`；OWID 再出版规则从 `ourworldindata.org/faqs` 直读核实。 |
| **GB/T 7714-2025**、**GB/T 15834-2011**、**GB/T 15835-2011**、**GB/T 9704-2012** 正文全文 | 国家标准公开系统（`openstd.samr.gov.cn`）对采标类不提供全文浏览，本轮仅检索摘要核验日期 | 均标中置信度，未引分条编号；落地前须从国标系统或正版库核对细则。 |
| **Our World in Data** 内部编辑风格指南与内部设计系统 | 未公开发布全文（仅在官网/招聘提及） | 仅引用可核验的 `about` 与 `faqs` 页面。 |
