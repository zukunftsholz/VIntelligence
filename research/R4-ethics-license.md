# R4 专项调研报告：伦理、授权、治理边界、生成式 AI、多语言与透明募资

> 调研定位：审定 Brand Spine 在六大交叉领域的边界与规则范式。\
> 方法：一手原文优先，二手来源标低置信度；区分须入品牌核心（L0–L4/`architecture`）的约束、L4 外部标准引用，以及不属品牌系统的组织/工程制度。

---

## 1. 范围与方法

### 1.1 调研范围
对照 Brand Spine 骨架（[01-architecture.md](../docs/01-architecture.md)、[04-total-architecture.md](../docs/04-total-architecture.md)、[05-residue-triage.md](../docs/05-residue-triage.md)）及盲区目录（[blindspots.json](../catalog/blindspots.json)），覆盖六大领域：
1. 公益传播与人物影像伦理（含技术社区活动拍摄与肖像/人格权）；
2. 开源与内容授权体系（代码/内容/字体/Logo、CC vs 商标冲突、REUSE 3.3/SPDX）；
3. 社区治理文件与品牌边界（Contributor Covenant 2.1/3.0、UCoC、Mozilla CPG、GitHub 社区健康文件）；
4. 生成式 AI 内容立场、版权可保护性与 C2PA/CAWG 机器溯源；
5. 多语言与全球社区（品牌词译名、BCP 47/CLDR、RTL 镜像边界）；
6. 募资透明度标准与财务合规边界。

### 1.2 实际读取来源统计与方法
- **亲读一手原文总数：42 份独立网页/规范**（接手前任有效缓存 **5 份**：Bond 着陆页、Contributor Covenant 2.1、Creative Commons FAQ 全文、OSI 许可列表、REUSE 3.3 规范；本轮 TLS 1.2 直拉亲读 **37 份**：Dóchas 伦理传播指南、Dignified Storytelling 10 原则、Wikimedia Commons/Foundation/Meta/Codex 10 份、Creative Commons 4.0 法律文本/CC0/商标与分会政策/AI 页 4 份、OSI OSD、SPDX Apache-2.0/OFL-1.1、Canonical UFL 1.0、Debian Logos/Trademark/GR 2026-002 3 份、Mozilla Trademark/CPG/l10n Fluent 4 份、Rust Foundation Trademark、Linux Foundation Trademark、Contributor Covenant 3.0、GitHub Community Health Files、C2PA 2.2 Explainer/Home、CAWG、USCO AI 页、English Wikipedia AI/LLM 2 份、Gentoo AI Policy、NetBSD Commit Guidelines、IETF BCP 47、W3C i18n Language Tags & HTML Dir 2 份、Unicode CLDR、Charity Navigator Methodology、Open Collective How It Works）。
- **剔除的失效缓存：1 份**（前任缓存 `https://www.radiaid.com/` 已被越南足球直播站 “Cakhia TV” 抢注，不代表 SAIH Radi-Aid，已剔除）。
- **辅助检索**：15 次 `search_web`（前任 6 次 + 本轮 9 次），用于定位 URL 与补全受阻机构概览。未亲读原文者一律标低置信度，不作硬性法律结论依据。
- **分层判定标尺**：(1) 直接约束对外识别性、视觉/文字表达或商标权属 → 按链归 L0/L1/L2/L3/L4/`architecture`；(2) 成熟跨组织技术/法律/行业协议 → L4 版本化外部引用，不抄入 `brand.json`；(3) 属人事/法务合规、代码评审、人身处分或财务审计 → 转存 `downstream-ops` 或 `downstream-product`。

---

## 2. 发现表与核心争议核查

### 2.1 一手与二手发现总表

| 主题 | 标准/政策/案例 | 要点 | 来源 URL | 置信度 |
|---|---|---|---|---|
| 公益影像伦理 | Dóchas *Guide to Ethical Communications*（更新自 2006 Code of Conduct & 2014 Illustrative Guide） | 三核心价值（尊严、平等、团结公正）+ 四项承诺（真实语境、当事人主导叙事、知情同意、人权与 Do No Harm）。具体操作：配图注并具名社区/地名；禁俯拍人物（尤其儿童）；避对弱势者用慢镜头或过度裁切；禁扭曲现实摆拍（如让轮椅使用者脱离轮椅），演员/模特须明示；涉敏匿名须关相机 GIS/剥离定位元数据并同步脱敏声像；GDPR 下留存同意记录、保留期与随时撤回删除流；群体活动用彩色挂绳/贴纸区分拍摄意愿；机构问责含投诉入口、年度董事会复核与儿童保护双人在场。 | https://dochas.ie/resources/ethical-communications/guide-to-ethical-communications/ | 高 |
| 公益影像伦理 | Bond *Putting the people in the pictures first* | 承接 Dóchas 与 CONCORD 并纳入 Bond Charter；知情同意为持续对话而非勾表，明确用途、渠道、期限及无条件拒绝或撤回权（不因拒绝影响受助服务）。（着陆页亲读，PDF 细则据检索摘要。） | https://www.bond.org.uk/resources/putting-the-people-in-the-pictures-first/ | 中（着陆页高 / PDF 细则低） |
| 公益影像伦理 | Dignified Storytelling *10 Principles* | 10 项原则：放大参与者自主声音、全流程 Do No Harm、呈现多维个体与社区、完整自由知情同意、削减偏见/污名与权力不对等、尊重当地规范、评估对人/社区/环境影响、合规数据保护、真实呈现现实与变革、赋能而非制造怜悯。 | https://dignifiedstorytelling.com/the-principles/ | 高 |
| 公益影像伦理 | Radi-Aid / SAIH（*Africa for Norway*、Rusty/Golden Radiator Awards、*How to Communicate the World*） | 以反讽批判西方公益传播中的「苦难色情（poverty porn）」与「白人救世主情结」，与 Barbie Savior 合发社媒指南反对志愿旅游消费儿童影像。（`radiaid.com` 被劫持，`saih.no` 308/404，仅据检索摘要。） | https://saih.no/（检索汇总，原文未直读） | 低 |
| 公益影像伦理 | Oxfam / Save the Children / MSF / ICRC 伦理内容指南 | 共性底线：Do No Harm 优先于募资、儿童须「监护人同意 + 儿童适龄赞同（assent）」、医疗/冲突场景严禁令受助者误以为拒拍影响救助、优先聘当地摄影师、限后期篡改与 AI 伪造实景。（Oxfam TLS 失败，ICRC 404，Save the Children/MSF 未直读原文。） | https://policy-practice.oxfam.org/resources/ethical-content-guidelines-upholding-the-rights-of-the-people-in-the-pictures-in-c-621696/（被阻挡，据检索摘要） | 低 |
| 技术社区影像 | Wikimedia Commons *Photographs of identifiable people* & *Personality rights* | 区分**版权许可**与**人格权/肖像权/公开权（right of publicity）**：美国公共场所拍摄通常不需同意，但多国法律对公共场所拍摄/发布/商用仍要求同意；未成年人/限制行为能力人须监护人同意；拍摄同意≠商业/自由许可发布同意；在商品或机构宣传中用人物照可能触发公开权或默示背书风险；文件页以 `{{Personality rights}}` 提示再使用者自行清权。 | https://commons.wikimedia.org/wiki/Commons:Photographs_of_identifiable_people ; https://commons.wikimedia.org/wiki/Commons:Personality_rights | 高 |
| 技术社区影像 | Wikimedia *Brand/Imagery* | 要求自然光、实景纪实、避免过度摆拍与按单一审美修图（修图须与被摄者沟通）；屏幕图建议 ≥ 1920×1080；叠字保对比度且不遮人脸/主体；插画保持手绘线稿风格、最小宽 ≥ 1.25 in / 31.75 mm、多元不符号化（tokenising）；执行 CC 署名四要素（Title/Author/Source/License）。 | https://meta.wikimedia.org/wiki/Brand/Imagery | 高 |
| 代码与内容许可 | OSI *Open Source Definition (v1.9)* & Approved Licenses | OSD 10 条标准；第 4 条明示开源许可可要求修改版使用**不同名称或版本号**以保护作者声誉（开源代码自由与品牌商标隔离的法理锚点）。Apache-2.0 第 6 条明文排除商标授权（仅留说明来源与复现 NOTICE 所需）。 | https://opensource.org/osd ; https://opensource.org/licenses ; https://spdx.org/licenses/Apache-2.0.html | 高 |
| 内容与公有领域 | Creative Commons *FAQ*、*CC BY 4.0 Legal Code* & *CC0 1.0 Legal Code* | (1) 不建议将 CC 用于软件（推荐 OSI/FSF）；(2) CC 4.0 §2(a)(1) 规定许可**不可撤销**（除非违约）；(3) CC 4.0 §2(b)(2) 与 CC0 §4 明文排除专利权与商标权；(4) CC 4.0 §2(b)(1) 仅放弃许可人**本人**必要限度内的肖像/人格权，**不影响第三方肖像/人格权**；(5) 含商标作品建议显式声明将商标排除出 CC 适用范围（例：Red Hat/Fedora）。 | https://creativecommons.org/faq/ ; https://creativecommons.org/licenses/by/4.0/legalcode.en ; https://creativecommons.org/publicdomain/zero/1.0/legalcode.en | 高 |
| Logo 授权争议 | Creative Commons *FAQ* & *Policies (Trademark Policy)* | CC FAQ 明文反对对 Logo/商标用 CC 许可：放任基于版权修改复用可能削弱选择性控权，致**丧失商标权**。CC 站点内容用 CC BY 4.0、法律文本用 CC0，但 **CC 商标与 Logo 不适用 CC 许可**，改以可随时撤销的《商标政策》有限授权（含变色对比度 ≥ 3:1 规则）；分会 Logo 权归总部且须预批。 | https://creativecommons.org/faq/ ; https://creativecommons.org/policies/ | 高 |
| Logo 授权实践 | Mozilla / Wikimedia / Linux Foundation 商标政策（反 CC 路径） | 均**不对 Logo 套 CC 许可**，采用「版权保留 + 公开《商标政策》预授权」：区分免审批指称/非商社区使用与须书面审批商业/活动/域名使用；代码许可不产生默示商标许可；保留因误导、贬损或违背使命随时撤销权。LF 给命名正反例（许 `<产品> for <商标>`，禁 `<商标> <产品>`、`<商标> Day`）；WMF 联名须同等强调且单色同步。 | https://www.mozilla.org/en-US/foundation/trademarks/policy/ ; https://foundation.wikimedia.org/wiki/Policy:Trademark_policy ; https://www.linuxfoundation.org/legal/trademark-usage | 高 |
| Logo 授权实践 | Debian Logos（双 Logo 分流）与 Rust Trademark Policy（CC-BY + 商标双层） | Debian 用**双标识**：Open Use Logo（LGPL-3.0-or-later OR CC BY-SA 3.0）供社区用；Restricted Use Logo（定制可撤销许可）限官方构建与成员非营利周边。Rust 将官方 Logo 图形按 CC-BY 发布但同页受商标政策管辖（禁冒充官方/含 official、售周边须书面批、RustConf 等词禁用）。法律评论（Pamela Chestek，二手低置信度）提示 CC 与商标混用易引发裸许可错觉与社区摩擦。 | https://www.debian.org/logos/ ; https://www.debian.org/trademark ; https://rustfoundation.org/policy/rust-trademark-policy/ | 高（Debian/Rust 原文高；Chestek 评论低） |
| 字体许可 | SIL *Open Font License 1.1* & Canonical *Ubuntu Font Licence 1.0* | SIL OFL 1.1（OSI 批准）：允许免费嵌入、修改、随软件打包售卖，但(1) 不得单独售卖字体软件；(2) 若声明 **Reserved Font Name (RFN)**，修改版（含格式转换/子集修改）不得沿用保留名；(3) 衍生字体须保持 OFL，排版文档不受传染。SPDX 区分 `OFL-1.1`、`OFL-1.1-RFN`、`OFL-1.1-no-RFN`。UFL 1.0 不授商标权，强制未实质修改衍生版保留原名加 `derivative X`，据检索摘要 Debian 将其判为 `non-free`（UFL 文本高置信度，Debian 讨论细则因断连标低置信度）。 | https://spdx.org/licenses/OFL-1.1.html ; https://canonical.com/legal/font-licence | 高（OFL/UFL 原文高；Debian 分类低） |
| 机器可读标注 | FSFE *REUSE Specification v3.3* (2024-11-14) & SPDX | 文件级版权与许可标注：(1) `LICENSES/` 存 SPDX 许可全文，非列表许可（如受限 Logo）用 `LicenseRef-[idstring]`；(2) 文本文件顶部注释 `SPDX-FileCopyrightText` + `SPDX-License-Identifier`；(3) 二进制资产（PNG/WOFF2 等）用伴随 `.license` 或 `REUSE.toml`（v1，含 `closest/aggregate/override` 与 glob，替代已废弃 DEP5）。 | https://reuse.software/spec-3.3/ | 高 |
| 社区治理文件 | Contributor Covenant *v2.1* & *v3.0*、Mozilla *CPG*、Wikimedia *UCoC* | CC 3.0 改用「鼓励行为/限制行为/其他限制（身份冒充、未署名来源、违规商业推广）」与修复式正义四级阶梯（Warning → Temporarily Limited Activities → Temporary Suspension → Permanent Ban），许可 CC BY-SA 4.0。Mozilla CPG 明确员工违约走 HR 处分、线下活动公示安全联系人；Wikimedia UCoC 由董事会批准且不可被地方架空，要求尊重自我称谓与代词。三者均属人身行为与处分制度，仅在「代表官方发言」与「尊重称谓/反仇恨符号」处衔接品牌。 | https://www.contributor-covenant.org/version/2/1/code_of_conduct/ ; https://www.contributor-covenant.org/version/3/0/code_of_conduct/ ; https://www.mozilla.org/en-US/about/governance/policies/participation/ ; https://foundation.wikimedia.org/wiki/Policy:Universal_Code_of_Conduct | 高 |
| 社区治理文件 | GitHub *Default Community Health Files* | 组织 `.github` 公开库支持默认文件：`ACCESSIBILITY.md`、`CODE_OF_CONDUCT.md`、`CONTRIBUTING.md`、`FUNDING.yml`、`SECURITY.md`、`VULNERABILITY_REPORT.yml`、`SUPPORT.md` 及模板。明文限制：不能替代仓库自带的 `LICENSE`。 | https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file | 高 |
| 生成式 AI 政策 | Gentoo *AI Policy* (2024-04) / NetBSD *Commit Guidelines* | 严格派：Gentoo 理事会禁止向官方项目提交 NLP AI 生成内容（版权/Copyleft、评审负担、商业 AI 伦理与能耗）；NetBSD 将 LLM 生成代码（Copilot/ChatGPT/Code Llama）推定为 *“presumed to be tainted code”*，未经 Core 书面批准禁提交。 | https://wiki.gentoo.org/wiki/Project:Council/AI_policy ; https://www.netbsd.org/developers/commit-guidelines.html | 高 |
| 生成式 AI 政策 | Debian *GR 2026-002* (2026-08) / English Wikipedia *WP:LLM* | 问责与限缩派：Debian GR 2026-002 Choice 5（*Responsible Use of Generative AI*）以 Condorcet 胜出——不背书也不禁止，贡献者负全责、禁盲投、鼓励但不强制披露；English Wikipedia `WP:LLM` 禁 LLM 生成或重写正文（翻译与本人草稿基础润色除外），要求编辑摘要披露，劝阻不透明用 LLM 写讨论页留言。 | https://www.debian.org/vote/2026/vote_002 ; https://en.wikipedia.org/wiki/Wikipedia:Large_language_models ; https://en.wikipedia.org/wiki/Wikipedia:Artificial_intelligence | 高 |
| 生成式 AI 与版权 | U.S. Copyright Office *AI Report* (2024–2025) & Wikimedia Commons *COM:AI* | USCO 2025-01 Part 2 *Copyrightability*（延续 2023 指引与 *Zarya of the Dawn*/*Thaler*）：纯 AI 生成、缺乏人类作者性的产出在美国无版权，人类创造性编排/实质修改部分可单独受保护。WMC `COM:AI` 指出跨法域分化：美/印尼无版权（`{{PD-algorithm}}`），英（CDPA s9(3) 50 年保护）、中国香港（Cap. 528）及中国大陆个案（*Li v Liu* 2023）可能存在版权；要求同时标 AI 引擎与提示者、建议留提示词、禁模仿在世艺术家/受保护角色。 | https://www.copyright.gov/ai/ ; https://commons.wikimedia.org/wiki/Commons:AI-generated_media | 高 |
| AI 溯源与信号 | C2PA *Explainer v2.2*、CAWG & Creative Commons *AI and the Commons (CC Signals)* | C2PA 经加密签名 Manifest（Content Credentials）嵌入来源与编辑史，以 `digitalSourceType` 标 AI/ML 介入，以硬绑定（哈希）+ 软绑定（水印/指纹）应对元数据剥离；声明 C2PA 不判内容真假，只证溯源链路与签名身份。CAWG 在其上扩展 Identity、Metadata、**Training and Data Mining**、**Consent (Draft)**。CC 强调传统 CC 许可不阻合理使用下 AI 训练，正推进 **CC Signals** 作为偏好信号与互惠机制。 | https://spec.c2pa.org/specifications/specifications/2.2/explainer/Explainer.html ; https://cawg.io/ ; https://creativecommons.org/ai-and-the-commons/ | 高 |
| 多语言与译名 | Wikimedia *Visual Identity Guidelines* / *Trademark Policy* vs Mozilla *l10n Fluent* | 两类范式：(1) **Wikimedia/Wikipedia 型**：图形（拼图球）全球统一，字标自 2001 年起**允许官方本地化**（字标字体从 Hoefler 迁至开源 Linux Libertine，配 Noto 非拉丁后备），《商标政策》将官方译名/音译（如 *Vikipedi*）整体入商标保护；(2) **Mozilla 型**：产品名（`Firefox`）禁直译，在 Fluent 中以独立 Term（`-brand-short-name`）隔离并按参数处理屈折语格变/大小写。 | https://foundation.wikimedia.org/wiki/Legal:Visual_identity_guidelines ; https://foundation.wikimedia.org/wiki/Policy:Trademark_policy ; https://meta.wikimedia.org/wiki/Brand/Typography ; https://mozilla-l10n.github.io/localizer-documentation/tools/fluent/basic_syntax.html | 高 |
| 多语言技术标准 | IETF *BCP 47* (RFC 5646 / 4647)、W3C *Language Tags* & Unicode *CLDR* | BCP 47（RFC 5646 语法 + RFC 4647 匹配）以 `language[-script][-region]`（如 `zh-Hans-CN`、`sr-Latn`）标准化标签；W3C 要求 HTML `lang` 遵循 BCP 47。Unicode CLDR（UTS #35，2026-10 发 v49）覆盖 100+ 语言日期、数字、货币、复数与排序，由 ICU/Fluent 消费。 | https://www.rfc-editor.org/info/bcp47 ; https://www.w3.org/International/articles/language-tags/ ; https://cldr.unicode.org/ | 高 |
| RTL 与品牌视觉 | Wikimedia Codex *Bidirectionality* & W3C *HTML `dir`* | 镜像边界：**须镜像**文本对齐、页面/导航流向、水平方向性图标（前进/返回箭头）、步骤进度条；**绝不镜像**照片与插画原方向（仅调图注对齐）、无方向图标、时钟/日历、对勾、右手持握图标、媒体播放控制、电话/邮编/URL/邮箱/数字及可能扭曲解读的图表。W3C 要求文档级用 `dir="rtl"`、禁仅靠 CSS 设基础方向、混合行内用 `<bdi>`/`dir="auto"`、用逻辑属性（`start`/`end`）。（Material Design BiDi 为 SPA 壳未直读。） | https://doc.wikimedia.org/codex/latest/style-guide/bidirectionality.html ; https://www.w3.org/International/questions/qa-html-dir | 高 |
| 募资与透明度 | Charity Navigator *Encompass Rating System* & Candid *Seals* | Charity Navigator 评美国 501(c)(3) 且需 3 年 IRS Form 990（不含 990EZ/990N/990PF），按四大信标（Accountability & Finance、Impact & Measurement、Leadership & Planning、Culture & Compensation）加权打 0–100 分（0–4 星）。Candid Seals（Bronze/Silver/Gold/Platinum）属自报分级披露徽章。（Candid 连接关闭，分级细则据检索标低置信度。） | https://www.charitynavigator.org/about-us/our-methodology/ratings/ ; https://www.candid.org/about/candid-seals-of-transparency（被阻挡） | 高（CN）/ 低（Candid） |
| 募资与透明度 | Open Collective *Transparent by Design* | 开源/草根社区「原生实时账本 + 财政托管（Fiscal Hosting）」模式：收支来源、凭证发票与余额实时公开，月度自动汇总，官网可嵌捐赠组件；合规、税务与账户由 Fiscal Host 承担。 | https://opencollective.com/how-it-works | 高 |

### 2.2 三大关键冲突的证据结论

1. **为什么主流共识反对对 Logo 套用 CC BY？**
   - **版权自由与商标控权对冲**：版权鼓励复制改作，商标以唯一来源识别与质量控制为前提。CC FAQ 警示对 Logo/商标用 CC 会削弱控权，甚至导致**商标权丧失**（裸许可与淡化）。
   - **不可撤销陷阱**：CC BY 4.0 §2(a)(1) 不可撤销，而商标许可须保留单方撤销权（CC *Right to revoke*、WMF 6.2）以应对欺诈、仇恨团体冒用或分会失格。
   - **混用制造社区误解**：CC 4.0 §2(b)(2) 虽排除商标权，但像 Rust 那样将矢量图按 CC-BY 释放再并置商标声明，仍易引发误解（2023 草案争议）。更稳妥的架构是：(A) **Mozilla / Wikimedia / CC / LF 模式**——保留版权 + 公开可撤销《商标政策》；(B) **Debian 双 Logo 模式**——Open Use Logo 与 Restricted Use Logo 分轨。
   - **公益摄影的 CC 冲突**：CC 4.0 不可撤销且 §2(b)(1) 不涵盖第三方肖像权，而 Dóchas/Bond/GDPR 赋予受访者**随时撤回同意权**，故受益人/受访者真实人像不得默认按 CC BY/CC0 公开。

2. **生成式 AI 的品牌边界在哪里？**
   - 代码提交规范（Gentoo/NetBSD/Debian GR）属**工程与法务制度（`downstream-ops`）**，不归品牌。
   - 品牌层须守三点：(a) **核心识别资产确权底线**——依 USCO 2025 Part 2，纯 AI 产出在美等主流法域无版权，故核心 Logo、吉祥物、主视觉禁用 AI 直接产出；(b) **纪实真实性**——公益纪实摄影禁用 AI 替代实拍；(c) **透明披露**——概念插画/对外文案用 AI 辅助时，L2 规定人眼可见标注，L4 引用 **C2PA / CAWG** 溯源标准。

3. **社区治理文件（CoC / GOVERNANCE / SECURITY）为何不进品牌系统？**
   - CoC 管人身行为与处分，`SECURITY.md` 管漏洞披露，`GOVERNANCE.md` 管投票与维护权。写入 Brand Spine 会撑破 ≤ 40 条规则预算，并混淆品牌 Steward 与社区治理/安全团队权责。
   - 仅保留三条窄接口：L0 `refusals` 不冲突；L2 `VOI` 包容性称谓对齐 CoC；L4 `trademark` 将严重违反 CoC 或仇恨/欺诈列为撤销授权触发条件。

---

## 3. 现有文档纠偏与新增盲区条目

### 3.1 对调研当时 Brand Spine 文档与 `catalog/blindspots.json` 的纠偏记录

| 位置 | 当时原文/摘要 | 风险诊断 | 建议修正 |
|---|---|---|---|
| 旧版索引的许可字段 | 标识与内容共用许可，商标条款只覆盖名称，字体许可未注明版本。 | 不可撤销的 CC BY 4.0 与受限主标使用条件冲突；遗漏图形标识会造成周边授权歧义；`OFL` 非标准 SPDX ID。 | `assets_license` 分列标识、内容、字体与代码；`trademark` 涵盖名称与图形标识。按字体实际许可记录 `OFL-1.1` / `OFL-1.1-RFN` / `OFL-1.1-no-RFN`。 |
| `docs/01-architecture.md` L108 | `assets_license: 标识/字体/图形各自的授权(CC BY / CC0 / 商标另行授权)` | 将「标识」与「CC BY / CC0」并列易误导套用。 | 明确按四类资产切割：标识（可撤销商标政策或 Debian 双标）、非商标图形/文档（CC-BY-4.0）、字体（SPDX ID）、代码（OSI）。 |
| `docs/04-total-architecture.md` §5.3 L141 | `规范只规定:标识不翻译;名称的本地化写法由 NAM 规则列出` | 混同图形标志与字标（Wikipedia 允许官方本地化字标并入商标，Mozilla 禁译产品词）。 | 拆为三项：图形标志不译不镜像；字标是否允许官方本地化；正文品牌词禁译（Mozilla 型）或白名单（Wikipedia 型）。 |
| `BS-IMG-01` | `applies: ["profile:npo"]`；仅问尊严与知情同意 | 范围偏窄（技术社区活动拍摄同样涉肖像权与 GDPR），漏「撤回同意 vs CC 不可撤销」冲突。 | `applies` 扩至 `["profile:npo", "profile:community"]`，配 `BS-IMG-05/06/08`。 |
| `BS-IMG-02` | `lands: "identity.IMG / identity.VOI"` | 漏 L4 版权确权（USCO 2025）与 C2PA 外部引用。 | `lands` 补 `governance.assets_license`，拆出 `BS-GOV-08`、`BS-IMG-09`、`BS-VOI-06`。 |
| `BS-GOV-01` | `代码/文档的开源许可与品牌商标许可的区别是否写明?` | 漏仓库内品牌图形资产被根目录 MIT/CC-BY 误覆盖的坑。 | 保留原题，新增 `BS-GOV-05`、`BS-GOV-06`。 |
| `BS-I18N-01` | `阿拉伯语/希伯来语等从右到左文字下,标识与版式是否需要镜像规则?` | 措辞易误导认为标识可镜像；一手规范明禁翻转图形标识与照片。 | 重写问句明禁翻转图形标识与照片，补 `BS-I18N-02/03`。 |
| `BS-TYP-01` | `字体许可是否允许再分发、嵌入、周边印刷与商用?` | 漏 OFL-1.1 RFN 对子集化改名的约束及非 DFSG 许可（UFL 1.0）。 | 保留原题，新增 `BS-TYP-04`。 |
| `BS-VOI-02` / `BS-VOI-03` | `BS-VOI-02` 混问沟通语气与安全流程；`BS-VOI-03` 缺 `profile:company` | 安全漏洞披露流程归 `SECURITY.md`（`downstream-ops`）；CoC 处分不归品牌。 | `BS-VOI-02` 聚焦对外沟通语气；`BS-VOI-03` 扩至 `always`，配 `BS-GOV-09` 画界。 |
| `BS-OPS-01` | `周边制作的供应商、可持续与劳工伦理有何要求?` `lands: "governance / expression"` | 供应链采购与劳工审核属 `downstream-ops`，不属 L3/L4。 | `lands` 改为 `intent.refusals(若为底线) + downstream-ops(采购合规)`。 |

### 3.2 新增盲区问题（18 条，可直接合入 `catalog/blindspots.json`）

> 沿用 `catalog/blindspots.json` 的 `area_order` 与字段结构（`id/area/q/why/lands/applies`），与原有 51 条无重复。

```json
[
  {
    "id": "BS-GOV-05",
    "area": "GOV",
    "q": "Logo 与核心图形标识是否避免套用 CC BY/CC0 许可，改由可撤销商标政策授权（或像 Debian 区分开放标与官方受限标）？",
    "why": "CC 官方明文反对对商标/Logo 使用 CC 许可：CC 不可撤销且鼓励改作，易引发裸许可与商标权丧失",
    "lands": "governance.assets_license + governance.trademark",
    "applies": ["always"]
  },
  {
    "id": "BS-GOV-06",
    "area": "GOV",
    "q": "品牌工具包与公开仓库内的矢量、位图、字体与文档是否按 SPDX 与 REUSE 3.3（.license 或 REUSE.toml + LicenseRef-*）做文件级许可标注？",
    "why": "防止品牌 Logo 被仓库根目录 MIT/CC-BY 误覆盖，确保下游工具可自动识别资产权属",
    "lands": "governance.assets_license(外部引用 REUSE 3.3 / SPDX)",
    "applies": ["profile:community", "profile:company"]
  },
  {
    "id": "BS-GOV-07",
    "area": "GOV",
    "q": "生态兼容/衍生项目的允许与禁止命名句式（如「X for 品牌」vs「品牌 X」/含商标域名），以及商标许可单方撤销条件是否写明？",
    "why": "规则模糊易致社区误踩红线或维权无据，须给可对照句式与撤销条款",
    "lands": "governance.trademark + architecture.entities",
    "applies": ["always"]
  },
  {
    "id": "BS-GOV-08",
    "area": "GOV",
    "q": "核心识别资产（Logo、吉祥物、主视觉图形）是否明文禁止由生成式 AI 直接产出？",
    "why": "主流法域对纯 AI 产出不予版权保护，存在无法确权与衍生侵权风险",
    "lands": "governance.assets_license + identity.LOGO / identity.IMG",
    "applies": ["always"]
  },
  {
    "id": "BS-GOV-09",
    "area": "GOV",
    "q": "行为准则（CODE_OF_CONDUCT.md）、项目治理（GOVERNANCE.md）与安全响应（SECURITY.md）等组织制度与品牌系统的边界是否显式切分？",
    "why": "防把社区处分、投票机制或漏洞流程塞进品牌手册，仅留拒绝清单、语气与商标撤销三条接口",
    "lands": "governance(边界声明，正文归 downstream-ops)",
    "applies": ["profile:community", "profile:npo"]
  },
  {
    "id": "BS-IMG-05",
    "area": "IMG",
    "q": "拍摄受益人、弱势群体或未成年人时，有无可核验的尊严拍摄红线（禁俯拍、禁伤病/衣不蔽体侵入特写、禁扭曲摆拍、演员代演须明示）？",
    "why": "抽象口号无法验收，须转为构图、机位、剪辑与披露的可判定规则",
    "lands": "identity.IMG + intent.refusals",
    "applies": ["profile:npo"]
  },
  {
    "id": "BS-IMG-06",
    "area": "IMG",
    "q": "真人肖像的「随时撤回知情同意权」与开源内容许可（如 CC 4.0 不可撤销且不涵盖第三方肖像权）的冲突如何隔离？",
    "why": "受访者照片按 CC 公开后无法法理撤回且易侵害肖像权/GDPR，须单独版权保留并设撤下 SLA",
    "lands": "governance.assets_license + identity.IMG(同意记录归 downstream-ops)",
    "applies": ["profile:npo", "profile:community"]
  },
  {
    "id": "BS-IMG-07",
    "area": "IMG",
    "q": "涉敏人物、未成年人或匿名受访者影像发布前，是否强制剥离 GPS/设备 EXIF 元数据并同步做声像身份脱敏？",
    "why": "只打码人脸而保留经纬度或未变声仍会暴露行踪，违背 Do No Harm",
    "lands": "identity.IMG + governance(发布前检查清单)",
    "applies": ["profile:npo"]
  },
  {
    "id": "BS-IMG-08",
    "area": "IMG",
    "q": "线下会议、黑客松等社区活动是否有现场拍摄知情告知、可视化拒绝标识（如红/绿挂绳或贴纸）及事后撤图联系人？",
    "why": "入场公告不等同于公开传播与商用同意，缺退出机制会损害社区成员隐私",
    "lands": "expression(活动配方) + downstream-ops(活动运营)",
    "applies": ["profile:community", "profile:npo"]
  },
  {
    "id": "BS-IMG-09",
    "area": "IMG",
    "q": "若允许非纪实插画使用生成式 AI，是否同时要求人眼可见标注与机器可读溯源凭证（C2PA Content Credentials），并声明自有素材的 AI 训练偏好信号（CAWG/CC Signals）？",
    "why": "口头说明难以验证来源，C2PA 正成溯源基线，宜由 L4 统一引用",
    "lands": "identity.IMG + governance(外部引用 C2PA / CAWG)",
    "applies": ["always"]
  },
  {
    "id": "BS-IMG-10",
    "area": "IMG",
    "q": "公益与纪实影像发布时，是否强制附带具体地域、时间与当地主体行动的语境图注，禁用泛化库存图拼接？",
    "why": "脱离语境易制造苦难奇观与刻板印象，掩盖当地伙伴与当事人的主体性",
    "lands": "identity.IMG + expression(年报/募资/社媒配方)",
    "applies": ["profile:npo"]
  },
  {
    "id": "BS-TYP-04",
    "area": "TYP",
    "q": "所选开源字体是否以精确 SPDX ID 登记（区分 OFL-1.1-RFN 与 OFL-1.1-no-RFN、Apache-2.0），评估 RFN 对 Web 子集化的改名要求，并排除非 DFSG 自由许可（如 UFL 1.0）？",
    "why": "修改含 RFN 的字体文件不可沿用原名；非 DFSG 字体会阻断 Linux 发行版与自由软件分发",
    "lands": "assets.typefaces[].license + governance.assets_license",
    "applies": ["profile:community", "profile:company"]
  },
  {
    "id": "BS-NAM-05",
    "area": "NAM",
    "q": "图形标志（symbol）、字标（wordmark）与正文品牌词是否分别制定本地化策略（如 Mozilla 禁译产品词并隔离为 Term vs Wikipedia 官方本地化字标并纳入商标保护）？",
    "why": "混为一谈会导致地方社区自行音译破坏识别，或把多语种项目锁死在单一拉丁字形",
    "lands": "identity.NAM + identity.LOGO + governance.trademark",
    "applies": ["always"]
  },
  {
    "id": "BS-I18N-02",
    "area": "I18N",
    "q": "多语言品牌资产目录、术语表与模板是否统一采用 IETF BCP 47 语言标签（含脚本子标签如 zh-Hans/zh-Hant），并委托 Unicode CLDR 处理日期/数字/复数格式？",
    "why": "自造语言码会破坏工具链，日期与复数规则属外部标准不应手写进品牌规范",
    "lands": "governance(外部引用 BCP 47 / CLDR) + assets",
    "applies": ["always"]
  },
  {
    "id": "BS-I18N-03",
    "area": "I18N",
    "q": "RTL（阿语/希伯来语等）语境中，是否明确「不镜像图形标识/照片/时间/对勾/媒体图标，仅镜像版式流与方向性图标」，并对嵌入式 LTR 品牌词/URL/数字做 BiDi 隔离？",
    "why": "翻转 Logo 损害商标一致，翻转播放/时钟图标违背通用认知，未隔离 LTR 词会破坏标点语序",
    "lands": "identity.LOGO + identity.CMP(UI 工程实现归 downstream-product)",
    "applies": ["profile:community", "profile:npo", "profile:company"]
  },
  {
    "id": "BS-VOI-06",
    "area": "VOI",
    "q": "使用生成式 AI 起草或润色对外官方文案/文档时，是否规定具名人类复核责任与披露触发条件（如编辑日志或文末说明）？",
    "why": "防 AI 幻觉与注水文案损害公信力，同时区分对外品牌披露与代码提交政策",
    "lands": "identity.VOI + governance",
    "applies": ["always"]
  },
  {
    "id": "BS-VOI-07",
    "area": "VOI",
    "q": "募资与影响报告文案对资金使用与成效的表述，是否禁止绝对化承诺（如「100%直达一线」），并要求每项核心数据可回溯至公开报表？",
    "why": "将透明信念转为可验证文案约束，防范过度承诺与虚假募捐风险",
    "lands": "identity.VOI + intent.promise",
    "applies": ["profile:npo", "profile:community"]
  },
  {
    "id": "BS-OPS-05",
    "area": "OPS",
    "q": "捐赠页与年报的品牌表达配方是否强制挂载公开财务/透明度入口（如 Open Collective 实时账本、审计年报/Form 990 或第三方评级页），并将账务审计与税务合规留在财务制度？",
    "why": "捐赠页须承载透明证明入口，会计准则、990 申报与财政托管协议属财务合规而非品牌规则",
    "lands": "expression(募资/年报配方) + downstream-ops(财务合规)",
    "applies": ["profile:npo", "profile:community"]
  }
]
```

---

## 4. 可测试规则范式（12 条，符合 Brand Spine Lint 规范）

> 说明：均为 ≤ 40 字祈使句，不含模糊词与 UI 组件词，附第三方可判定 `test` 与示例追溯（落地时替换为项目实际 `P*` ID）。

| ID | 所属域 | 建议 `tier` | 规则正文（≤ 40 字祈使句） | 可测试判定条件 (`test`) | 示例追溯 (`why`) | 正例 (`do`) / 反例 (`dont`) | 依据来源 |
|---|---|---|---|---|---|---|---|
| `IMG-E01` | `IMG` | `invariant` | 拍摄受益人或儿童时保持平视或略仰视角，禁止俯拍镜头。 | 检视画面透视线与机位，镜头高度不高于被摄者双眼水平线。 | P-尊严（源自 B-选平等协作而非怜悯施舍） | 正：与受访儿童平视对话拍其学习场景 / 反：高机位俯拍孤立哭泣儿童特写 | [Dóchas Guide](https://dochas.ie/resources/ethical-communications/guide-to-ethical-communications/) |
| `IMG-E02` | `IMG` | `invariant` | 禁用无有效知情同意编号的可识别近景人像；模特代演须明示。 | 每张可识别近景人像在资产库可查未撤回同意编号，或图注标「情景演绎/模特」。 | P-尊严（源自 R-绝不未经同意消费他人影像） | 正：图注含编号或「由志愿者情景演绎」 / 反：无同意记录的受助者特写上线募资页 | [Dóchas Guide](https://dochas.ie/resources/ethical-communications/guide-to-ethical-communications/) ; [WMC Identifiable](https://commons.wikimedia.org/wiki/Commons:Photographs_of_identifiable_people) |
| `IMG-E03` | `IMG` | `strong` | 公益与纪实照片须附具名地域与主体行动图注，禁用泛化库存图。 | 图注同时含具体国家/社区地名与人物行动说明，且照片为该项目实拍而非无关图库。 | P-真实（源自 B-选真实语境而非廉价煽情） | 正：「危地马拉奇马尔特南戈社区倡导者玛丽亚准备访谈」 / 反：「非洲某地等待援助的孩子们」 | [Dóchas Guide](https://dochas.ie/resources/ethical-communications/guide-to-ethical-communications/) ; [Bond](https://www.bond.org.uk/resources/putting-the-people-in-the-pictures-first/) |
| `IMG-E04` | `IMG` | `invariant` | 匿名或涉敏人像发布前须剥离 GPS/设备 EXIF 并同步隐去可识别体征。 | 元数据工具验证 GPS 与设备序列号为空，画面无可辨认面部、独特纹身或地标。 | P-无害（源自 R-绝不因传播危及当事人安全） | 正：剥离 EXIF 后用背影/剪影并变声 / 反：只给眼部打黑条却留手机 GPS 经纬度 | [Dóchas Guide](https://dochas.ie/resources/ethical-communications/guide-to-ethical-communications/) ; [WMC Personality](https://commons.wikimedia.org/wiki/Commons:Personality_rights) |
| `IMG-A01` | `IMG` | `invariant` | 品牌标识、吉祥物与纪实摄影禁用生成式 AI 产出。 | 核查工程源文件或实拍底片，确认 100% 为人类原创或实拍，无 AI 生成来源。 | P-确权与真实（源自 B-选诚实可信而非廉价产出） | 正：设计师绘制 SVG 源文件 / 反：Midjourney 生成主 Logo 或「灾区儿童」模拟照 | [USCO AI](https://www.copyright.gov/ai/) ; [WMC COM:AI](https://commons.wikimedia.org/wiki/Commons:AI-generated_media) |
| `IMG-A02` | `IMG` | `strong` | 概念插画使用 AI 辅助时须在图注标明模型并保留 C2PA 凭证。 | 图注含「AI 生成/辅助」与模型名，成品可被 C2PA 验证器检出 `digitalSourceType`。 | P-透明（源自 R-绝不隐瞒合成内容身份） | 正：图注「由某模型生成，经团队编辑」并留 C2PA 签名 / 反：无标识混入实拍与手绘 | [C2PA 2.2 Explainer](https://spec.c2pa.org/specifications/specifications/2.2/explainer/Explainer.html) ; [WMC COM:AI](https://commons.wikimedia.org/wiki/Commons:AI-generated_media) |
| `LOGO-R01` | `LOGO` | `invariant` | RTL 语境下绝不水平翻转图形标识或照片，仅将锁定位置右置对齐。 | 与 LTR 官方矢量叠放比对，标识轮廓与朝向 100% 一致，无水平镜像。 | P-识别一致（源自 B-选全球统一识别而非局部迎合） | 正：阿语海报标识置右上角且不翻转 / 反：随版式水平镜像不对称 Logo | [Wikimedia Codex BiDi](https://doc.wikimedia.org/codex/latest/style-guide/bidirectionality.html) |
| `LOGO-C01` | `LOGO` | `strong` | 联名或赞助露出须遵循同等视觉体量，单色场景各方同步单色。 | 测双方标识视觉面积差 ≤ 15%；任一方为单色时主品牌标识亦为单色。 | P-平等合作（源自 B-选平等协作而非依附背书） | 正：联合活动双标等高同为纯白反色 / 反：赞助商彩色大标压过主品牌小标 | [Wikimedia VIG §21](https://foundation.wikimedia.org/wiki/Legal:Visual_identity_guidelines) |
| `NAM-I01` | `NAM` | `invariant` | 非英语正文中主品牌词保持规定原拼写，禁止字面直译。 | 抽检非英语物料，主品牌词 100% 匹配官方词形表，无未授权直译或简写。 | P-识别一致（源自 B-选清晰归属而非随意变体） | 正：中文写「使用 Firefox 浏览器」（*Wikipedia 型可改为仅用官方译名表所列字标与译名*） / 反：擅自意译为「火狐狸浏览软件」 | [Mozilla l10n Fluent](https://mozilla-l10n.github.io/localizer-documentation/tools/fluent/basic_syntax.html) ; [WMF TM](https://foundation.wikimedia.org/wiki/Policy:Trademark_policy) |
| `TYP-L01` | `TYP` | `strong` | 品牌及非拉丁后备字体仅用 OSI/DFSG 开源字体并标注 SPDX ID。 | `assets.typefaces[].license` 为合法 SPDX ID（`OFL-1.1`、`Apache-2.0` 等），工具包附完整许可。 | P-可复现（源自 B-选社区可复现而非封闭精致） | 正：Montserrat + Noto（均 `OFL-1.1`） / 反：仅购单机商用字库或非 DFSG 字体 | [SIL OFL 1.1](https://spdx.org/licenses/OFL-1.1.html) ; [Wikimedia Typography](https://meta.wikimedia.org/wiki/Brand/Typography) |
| `VOI-I01` | `VOI` | `strong` | 公益叙事以当地个体或社区为行动主语，不将组织或捐赠者写为救世主。 | 抽检案例故事主句，主语为当地行动者/社区，不含「拯救/施舍/无助受害者」。 | P-平等叙事（源自 B-选与社区同行而非替社区发声） | 正：「当地工程师团队搭建了监测网，我们提供了开源工具」 / 反：「你的捐款拯救了无助村民」 | [Dóchas Guide](https://dochas.ie/resources/ethical-communications/guide-to-ethical-communications/) ; [Dignified Storytelling](https://dignifiedstorytelling.com/the-principles/) |
| `VOI-T01` | `VOI` | `strong` | 募资文案凡提资金占比或成效数据须直链公开账本，禁用「100%直达」表述。 | 含金额或占比的募资页有有效公开账本/年报链接，全文无「100%全部用于」等绝对表述。 | P-可核验透明（源自 B-选可核验事实而非情绪号召） | 正：列明统计期、支出用途和账本链接 / 反：隐去管理成本，承诺捐款全额转付 | [Open Collective](https://opencollective.com/how-it-works) ; [Charity Navigator](https://www.charitynavigator.org/about-us/our-methodology/ratings/) |

*(附加可选范式 `VOI-A01`，供允许 AI 辅助写作的项目：`strong` / `VOI` — 「对外公告或文档含 AI 辅助起草须经具名人类复核并在文末或日志披露。」`test`：修订记录或文末载明复核人与 AI 辅助环节，无未审直出文本。依据：[Wikipedia WP:LLM](https://en.wikipedia.org/wiki/Wikipedia:Large_language_models) / [Debian GR 2026-002](https://www.debian.org/vote/2026/vote_002)。)*

---

## 5. 分层判断表（防层级污染防火墙）

> 归属三类：**品牌核心（L0/L1/L2/L3/L4/`architecture`）** ｜ **L4 外部标准引用** ｜ **组织其他制度（`downstream-ops` / `downstream-product`）**

| 主题 | 建议归属 | 理由 | 层级污染风险 |
|---|---|---|---|
| 绝不消费苦难/绝不隐瞒 AI/绝不虚假募捐底线 | **L0 `intent.refusals` & `beliefs`** | 属价值观取舍与拒绝清单，是下游影像与语气规则的追溯根。 | 低。跳过 L0 直接在 L2 写零散伦理条款会产生孤儿规则。 |
| 受益人拍摄视角、图注语境、去救世主叙事 | **L2 `identity.IMG` + `identity.VOI`** | 直接定义品牌视觉与文案表达，可写成 ≤ 40 字可测试规则。 | 中。L2 只留硬规则，勿将整本培训手册抄入；细则由 L4 引用外部指南。 |
| Dóchas / Bond / Dignified Storytelling 行业手册 | **L4 外部标准引用** | 行业成熟自愿准则，L4 声明采纳版本即可。 | 高（若全文内联会撑破规则预算）。 |
| GDPR 同意书存档、保留期、儿童保护双人监督与背景审查 | **组织其他制度（`downstream-ops` 法务/隐私/儿童保护）** | 法定数据保护与人身安全 SOP，由法务与 Safeguarding Officer 执掌，非品牌 Steward 职责。 | **极高**。塞入品牌规范会让设计师承担无法履行的法定责任。 |
| 线下会议拍摄红/绿挂绳与报名告知 | **L3 表达配方（会议物料卡）+ `downstream-ops`（活动运营）** | 挂绳辨识与提示牌属 L3 物料组合；报名条款与撤图工单属活动运营。 | 中。L3 仅定物料配方，不将现场隐私法审写入 L2。 |
| 真人照片「撤回同意权」与 CC 许可冲突隔离 | **L4 `governance.assets_license`**（许可边界）+ **`downstream-ops`**（撤图执行） | 决定人像不得用不可撤销 CC 属资产授权治理（L4）；撤回删除 SLA 属运维/法务流程。 | 中。L4 不显式排除则运营会误按默认 CC BY 4.0 发布造成不可逆事故。 |
| 代码开源许可（MIT / Apache-2.0 / GPL / MPL） | **L4 外部标准引用（OSI）** + **工程/法务制度** | L4 只需声明代码许可（OSI）与商标权隔离（Apache-2.0 §6）。 | 高。品牌规范不得干涉具体代码库选 MIT 还是 GPL。 |
| Logo / 图形标识授权与商标政策（含撤销权与允许命名句式） | **L4 `governance.assets_license` + `governance.trademark`** | 属品牌治理核心，直接约束衍生、联名与维权。 | 低。真正风险是错套 CC BY/CC0 或漏图形商标声明。 |
| 字体许可（SIL OFL 1.1 RFN / Apache-2.0 / 排非 DFSG） | **L2 `assets.typefaces[].license`** + **L4 `governance.assets_license`（SPDX）** | 决定社区能否合法复现、嵌入与子集化字体。 | 低。只用精确 SPDX ID，不粘贴字体法律全文。 |
| 资产文件级版权与许可标注（REUSE 3.3 / SPDX / `LicenseRef-*`） | **L4 外部标准引用**（执行落在仓库 CI） | L4 声明遵循 REUSE 3.3，具体 `.license`/`REUSE.toml` 由仓库工具链校验。 | 中。在品牌文档手写维护逐文件许可表极易过时。 |
| 行为准则（Contributor Covenant 2.1/3.0、UCoC、Mozilla CPG） | **组织其他制度（`downstream-ops` 社区治理）** | 管理人身行为、骚扰调查与封禁处分，与视觉/传播识别正交。 | **极高**。仅在 L0 拒绝、L2 包容用语、L4 商标撤销留 3 条窄接口。 |
| `GOVERNANCE.md` / `CONTRIBUTING.md` / `SECURITY.md` / GitHub 健康文件 | **组织其他制度（`downstream-ops` 项目治理与安全工程）** | 规范决策投票、代码贡献与漏洞披露。 | **极高**。仅危机/道歉对外沟通语气回落 L2 `VOI`，其余转存 `ops`。 |
| 贡献者能否用 LLM 写代码（Gentoo/NetBSD/Debian GR） | **组织其他制度（`downstream-ops` 工程与法务提交政策）** | 关乎代码评审与软件版权污染，属技术委员会权限。 | **极高**。品牌系统无权规定程序员能否用 Copilot 写代码。 |
| 核心品牌资产禁 AI 产出 & 宣传插画/文案 AI 标注 | **L4 `governance.assets_license`**（确权底线）+ **L2 `IMG`/`VOI`**（标注规则） | 直接关系资产确权（USCO 2025）与受众信任。 | 低。作用域限于对外品牌视觉与传播，不外溢至内部工程工具。 |
| C2PA Content Credentials / CAWG / CC Signals | **L4 外部标准引用** | 跨行业加密溯源与机器信号协议，签名与发布流水线归工程/运营。 | 中。品牌规范只提保留并验证 C2PA，不手写加密技术细节。 |
| 图形不翻译、字标是否本地化、正文品牌词禁译/白名单 | **L2 `identity.NAM` + `identity.LOGO`** + **L4 `governance.trademark`** | 决定多语言接触点辨识度与译名商标权属。 | 低。须分开规定图形标志、字标与正文词。 |
| BCP 47 语言标签、Unicode CLDR 与 Fluent/CSS BiDi 工程实现 | **L4 外部标准引用（BCP 47/CLDR）** + **`downstream-product`（UI/i18n 工程）** | 日期/复数算法与 HTML `<bdi>`/CSS 逻辑属性属前端与 i18n 工程。 | **高**。品牌层只导出 RTL 不镜像 Logo/照片/非方向图标 + 锁定右置，不介入组件 CSS。 |
| 募资/年报文案诚实数据表述与透明账本入口 | **L2 `identity.VOI`**（文案红线）+ **L3 `expression`**（捐赠页/年报配方） | 透明信念在对外渠道的可测试表达。 | 中。L3 要求挂载账本/年报链接，不规定会计科目。 |
| 财务审计、IRS Form 990、财政托管协议、Charity Navigator/Candid 申报 | **组织其他制度（`downstream-ops` 财务与法务合规）**；评级徽章仅作 **L3/L4 外部引用** | 税务申报、审计准则、董事会独立性与薪酬治理属法人财务职责。 | **极高**。把 Form 990 或开销比率塞入品牌规范属制度越界。 |

---

## 6. 未能核实 / 被阻挡事项

以下来源未能直读一手原文（均未绕过 403/TLS/登录墙），正文提及之处均已标**低置信度**或以其他一手原文替代：

| 目标对象 | 尝试 URL | 状态与原因 | 处理与置信度 |
|---|---|---|---|
| Radi-Aid 官网 | `https://www.radiaid.com/` | **域名被劫持**（HTTP 200 返回越南语足球直播站 “Cakhia TV” 59KB） | 已剔除该失效缓存，未采信内容。 |
| SAIH（Radi-Aid 发起方） | `https://saih.no/` ; `https://www.saih.no/english` | 分别返回 HTTP `308` 与 `404` | 奖项与社媒指南据 `search_web` 汇总，标**低置信度**。 |
| Dóchas 旧版 Code 页面与镜像 | `https://dochas.ie/about/ethical-communications/code-of-conduct-on-images-and-messages/` ; `https://spotlight.dochas.ie/` ; `https://developmenteducation.ie/resource/dochas-code-of-conduct-on-images-and-messages/` | 远程连接意外关闭 | 已用新版主文 `https://dochas.ie/resources/ethical-communications/guide-to-ethical-communications/`（35.6 KB，高置信度）替代。 |
| Oxfam 伦理内容与包容语言指南 | `https://policy-practice.oxfam.org/resources/ethical-content-guidelines-upholding-the-rights-of-the-people-in-the-pictures-in-c-621696/` ; `.../inclusive-language-guide-621487/` | Windows PowerShell 5.1 SSL/TLS 握手失败（疑似强制 TLS 1.3 或 WAF） | 未绕过；仅据 `search_web` 概述标**低置信度**。 |
| Bond 手册 PDF 全文 | `https://www.bond.org.uk/resources/putting-the-people-in-the-pictures-first/` | 着陆页直读（2.1 KB），内链 PDF 未解析 | 着陆页**高置信度**，手册细则标**低置信度**。 |
| ICRC / Save the Children / MSF 影像伦理手册 | `https://www.icrc.org/en/document/ethical-content-gathering-public-communications` 等 | ICRC 路径 404；Save the Children 与 MSF 未直读全文 | 共性归纳据 `search_web` 摘要，标**低置信度**。 |
| Candid (GuideStar) 透明度印章页 | `https://www.candid.org/about/candid-seals-of-transparency` ; `https://learn.candid.org/seals-of-transparency/` | 远程连接意外关闭 | Bronze/Silver/Gold/Platinum 四级细分标**低置信度**（同域已用 Charity Navigator 与 Open Collective 一手原文兜底）。 |
| Open Collective 文档站 | `https://documentation.opencollective.com/getting-started/about-open-collective` | 远程连接意外关闭 | 已用主站 `https://opencollective.com/how-it-works`（4.8 KB）一手原文替代。 |
| Material Design BiDi & Mozilla Brand 站 | `https://m2.material.io/design/usability/bidirectionality.html` ; `https://brand.mozilla.com/all-brands` | 纯客户端 JS SPA 空壳（15–43 字节） | 已用 `doc.wikimedia.org/codex/latest/style-guide/bidirectionality.html` 与 `w3.org/International/questions/qa-html-dir` 替代。 |
| Debian Wiki UFL 评估页 | `https://wiki.debian.org/DebianFontLicence` | 远程连接意外关闭 | Canonical UFL 1.0 第 2.3 条已直读（高置信度）；Debian 判 `non-free` 讨论细则标**低置信度**。 |
| Pamela Chestek 专著/博客与 SFC 2023 博客 | `https://sfconservancy.org/blog/2023/apr/12/rust-foundation-trademark-policy-draft/` ; OUP 章节 | SFC 路径 404，OUP 付费 | 未作唯一依据；CC vs 商标论断均锚定 CC FAQ、CC BY 4.0、CC Policies、Mozilla/WMF/LF/Debian/Rust 8 份一手原文。 |
| Wikimedia Meta 部分子页 & Mozilla l10n 旧路径 | `meta.wikimedia.org/wiki/Localised_Wikipedia_logos` ; `Affiliate_logo_guidelines` ; `mozilla-l10n.github.io/styleguides/general/index.html` ; `contributor-covenant.org/versions/` | HTTP 404 | 已用 `foundation.wikimedia.org/wiki/Legal:Visual_identity_guidelines`、`Policy:Trademark_policy` 及 `mozilla-l10n.github.io/localizer-documentation/tools/fluent/basic_syntax.html` 一手替代。 |
