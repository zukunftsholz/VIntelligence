# R3 案例核实、一线补充与商标政策架构对照报告

> 调研日期：2026-12-10（核实基准为各组织公开页面与仓库最新文件）\
> 核实对象：`docs/02-cases.md` 全部案例断言、`docs/04-total-architecture.md` §2（五态与继承深度）、§7（生命周期）、§9（参考案例对照）\
> 方法：一手原文优先；遇 403、超时或 JS 空壳页不绕过，标注 `[低置信度·未亲读原文]`。

---

## 1. 范围与方法

- **亲读可读网页总量**：**76 个去重网页**（HTTP 200 且正文 > 200 字节）：
  - 断点缓存 **7 篇**（Mozilla 商标政策/Protocol/Open Design 博客/Wikipedia 条目，Wikimedia Brand/Affiliates/Trademark Policy）；
  - 本轮直接拉取并解析 **69 篇**官方页与 GitHub 规范（含 Linux Foundation、CNCF、Apache、GOV.UK、GNOME、KDE、GitLab、Rust Foundation、rustacean.net、PSF、OSMF、Signal、Tor Project、ISRG/Let's Encrypt、EFF、Creative Commons、Hyperakt、MSF、Greenpeace、OSI、SFC/Git、OpenSSF、DPGA、mySociety、Mastodon、Matrix、Debian、Ubuntu/Canonical、Kubernetes/KCD、Sovereign Tech Agency、The Turing Way 等）。
  - 合计 **75 篇一手官方/设计方页面 + 1 篇 Wikipedia 辅助条目**。
- **辅助检索**：**17 次**（断点 2 次 + 本轮 15 次），用于定位最新 URL 及对受阻页（Blender、Code for America、Model Trademark Guidelines、ICRC、Mozilla 2024 博客、Firefox Acorn）多源核对。
- **判定标准**：
  - `✅ 准确`：核心事实与一手原文一致。
  - `⚠️ 部分准确`：大方向有依据，但存在过时、混用概念、以偏概全或将框架假设反投射到案例的问题。
  - `❌ 错误`：与一手事实直接相悖或张冠李戴。
  - `❓ 无法核实`：核心页面全受阻且无可靠一手佐证。

---

## 2. 既有文档逐条核实表（A）

> 对应 `docs/02-cases.md` 与 `docs/04-total-architecture.md` §7/§9。

| 原断言（来源位置） | 判定 | 证据与 URL | 建议修改 |
|---|---|---|---|
| **Mozilla**：Open Design 2017「把『可被改造』写进品牌」（`02` L7） | ⚠️ 部分准确 | 2016.6–2017.1 与 Johnson Banks 合作的 Open Design 开放的是**重塑过程**与开源字体 Zilla Slab（[blog.mozilla.org/opendesign/](https://blog.mozilla.org/opendesign/)），并非开放商标改作。Mozilla 现行政策明确禁止改标：*“Don’t modify Mozilla’s trademarks, abbreviate them, or combine them...”*（[mozilla.org/en-US/foundation/trademarks/policy/](https://www.mozilla.org/en-US/foundation/trademarks/policy/)）。且 **2024 年 12 月** Mozilla 携手 JKR 发布「Reclaim the internet」全面重塑，退役 2017 年 `moz://a` 字标，启用新定制字标与像素旗帜 `M`（致敬 1998 恐龙）`[低置信度·2024 官博直链 404，经多源检索交叉核实]`。 | 改为「开放重塑**过程**（2017 Open Design，2024 年由 JKR 重塑迭代并退役 `moz://a`）；商标标识本身仍严禁擅改」。删除「把『可被改造』写进品牌」。 |
| **Mozilla**：「品牌层（Mozilla 品牌）与产品层（Protocol）分离——正是我们 §6 单向接口的原型」（`02` L7、L39；`04` §9） | ❌ 错误（张冠李戴） | [protocol.mozilla.org/](https://protocol.mozilla.org/)（v22.0.0）与 [github.com/mozilla/protocol README](https://raw.githubusercontent.com/mozilla/protocol/main/README.md) 写明：*“Protocol is a design system for Mozilla and Firefox **websites**. Currently, it’s used primarily by the Mozilla **Marketing Websites** team as the front-end for `www.mozilla.org`.”* 真正面向 Firefox 浏览器**产品 UI** 的系统是 Photon → Proton → **Acorn**（[acorn.firefox.com](https://acorn.firefox.com/latest/acorn) `[JS壳页，经检索核实]`）。Mozilla 实为**三层分家**：企业/使命品牌层 vs 营销网站 DS（Protocol）vs 浏览器产品 UI DS（Acorn）。 | 更正 Protocol 为**营销官网设计系统**；品牌↔产品分离应举「Mozilla 品牌 vs Firefox Acorn（产品 UI），中间夹营销网站层 Protocol」。 |
| **Mozilla**：Foundation / Corporation / Firefox 关系与商标共存（`04` §9） | ⚠️ 部分准确 | [mozilla.org/en-US/about/governance/organizations/](https://www.mozilla.org/en-US/about/governance/organizations/) 明确 Mozilla 为 **hybrid organization**：501(c)(3) Mozilla Foundation 全资持有应税子公司 Mozilla Corporation（开发 Firefox），另设 Mozilla.ai/Ventures 等；Mozilla Italia 等社区组织与基金会无官方隶属关系。商标政策统一管辖两实体，允许名义/兼容文字表述，禁用于分叉软件名、域名或商品（[trademarks/policy/](https://www.mozilla.org/en-US/foundation/trademarks/policy/)）。 | 补注「非营利基金会 + 全资商业子公司」双实体特征，不与纯社区 NPO 混同；注明社区组织不自动获官方背书。 |
| **Wikimedia**：「2022 品牌更新」（`02` L8） | ⚠️ 部分准确（过度简化） | 2020 年 WMF 与 Snøhetta 推进 **2030 Movement Brand Project**，拟以「Wikipedia」统一基金会与运动命名（[2030_movement_brand_project](https://meta.wikimedia.org/wiki/Communications/Wikimedia_brands/2030_movement_brand_project)），遭 2020.6.23 社区《改名公开信》（[Community_open_letter_on_renaming](https://meta.wikimedia.org/wiki/Community_open_letter_on_renaming)）与 RfC 反对；董事会 2020.9 暂停、2021.9 终止改名，2021.10 归档。2022–2023 并非整体重塑，而是 Meta 门户整理（[meta.wikimedia.org/wiki/Brand](https://meta.wikimedia.org/wiki/Brand)）、附属命名支持、2022.9–10 征集（3,235 份投稿）并于 2023.3 公布的 **“The Sound of All Human Knowledge”声音标志**（[Communications/Sound_Logo](https://meta.wikimedia.org/wiki/Communications/Sound_Logo)），以及 2022.12 推出独立 UX 设计系统 **Codex**（[doc.wikimedia.org/codex/latest/](https://doc.wikimedia.org/codex/latest/)）。 | 改为「2020 社区抵制改名 → 2022–2023 转向声音标志征集 + Meta 门户更新 + Codex 独立 UX 系统」。 |
| **Wikimedia**：「社区与基金会共同署名的品牌；把『拒绝清单』与可及性写进规范」（`02` L8） | ⚠️ 部分准确 | 法律上所有商标归 WMF **单一持有**（[Policy:Trademark_policy](https://foundation.wikimedia.org/wiki/Policy:Trademark_policy) §1.3），非法律共署；但政策按社区意愿起草、重大修订须三语公示 ≥ 30 天（§7.1），并设**免许可 Wikimedia Community Logo**（§3.4）、站内自由二创 vs 站外严控（§2.1/3.1）与 **Quick License**（§4.1）。§5 的 Prohibited uses（仿站、错链、冒充）非 L0 价值观拒绝清单；无障碍主要在 Codex 与 Visual Identity Guidelines。 | 改为「基金会单一持标 + 社区共治（30 天公示、Community Logo 免费池、Quick License）」，不称「共同署名」或把法律禁令当价值观拒绝清单。 |
| **Wikimedia**：chapters / thematic organizations / user groups 属衍生/分会（`04` §9；§2 将地方分会划入免审批 `derived`） | ⚠️ 部分准确（机制误读） | [Wikimedia_movement_affiliates](https://meta.wikimedia.org/wiki/Wikimedia_movement_affiliates) 设三类官方附属组织：40 Chapters（独立非营利法人）、2 Thematic Organizations、143 User Groups，由 AffCom 认定。但 [Trademark_policy §1.4.2](https://foundation.wikimedia.org/wiki/Policy:Trademark_policy) 规定附属组织**须与 WMF 签协议**方可使用受保护商标（FAQ 1.5 明言防裸许可）。 | 保留组织形态参考，纠正 `docs/04` §2 将分会划入免审批 `derived` 的错误。 |
| **Linux Foundation / CNCF**：「项目标识与基金会背书锁定组合；阶段↔品牌关系（sandbox/incubating/graduated）」（`02` L9；`04` §7/§9） | ⚠️ 部分准确（较大偏差） | 核对 [cncf/sandbox project-onboarding.md](https://raw.githubusercontent.com/cncf/sandbox/main/.github/ISSUE_TEMPLATE/project-onboarding.md) 与 [cncf/foundation website-guidelines.md](https://raw.githubusercontent.com/cncf/foundation/main/policies-guidance/website-guidelines.md)（2025.7 更新）：① **Sandbox 入驻完成前即须将商标转让给 LF**；② **Sandbox 项目首页即可挂 CNCF Logo** + “We are a CNCF sandbox project.”；③ **Incubating 与 Graduated 用同句页脚背书**（“We are a CNCF project.” + CNCF Logo），各项目保持 **100% 独立视觉**，非「孵化不用父标、毕业进 `core` 视觉继承」；④ Archived 后商标仍由 CNCF/LF 托管，仅禁续用成熟度标签（[toc/process/archiving.md](https://raw.githubusercontent.com/cncf/toc/main/process/archiving.md)）。按阶段阶梯解锁父标与命名权的实证是 **OpenSSF**（表 B）。 | 修正 `04` §7/§9：CNCF 属「入沙移标 + 页脚背书 + 独立视觉（House of Brands）」；阶段阶梯解锁父标改引 **OpenSSF**。 |
| **Linux Foundation / CNCF**：「以法律文本为主、缺少设计意图」（`02` L9） | ❌ 错误 | [cncf.io/brand-guidelines/](https://www.cncf.io/brand-guidelines/) 含完整视觉系统与意图陈述（“Our logo is our flag”、Clarity City 字体、CNCF Blue/Turquoise/Pink 色板、留白、PPT 模板、终端主题）；[cncf/artwork](https://raw.githubusercontent.com/cncf/artwork/main/README.md) 维护全项目 18+ 变体矢量库。[linuxfoundation.org/legal/trademark-usage](https://www.linuxfoundation.org/legal/trademark-usage) 才偏法律条款，二者分层维护。 | 删去「缺少设计意图」，改为「法律商标政策（LF）与视觉手册（CNCF）分层维护」。 |
| **Apache (ASF)**：「『Apache X』命名、Powered by、项目商标政策、孵化器」（`04` §9） | ⚠️ 部分准确（孵化与视觉均与 `04` §7 相反） | [apache.org/foundation/marks/pmcs](https://www.apache.org/foundation/marks/pmcs) 与 [marks/](https://www.apache.org/foundation/marks/) 证实 TLP 强制 `Apache Foo` 命名、`*.apache.org` 主站、固定回链、DOAP 元数据及 `Powered By` 徽章。但两处与 `04` §7 相反：① [incubator.apache.org/guides/branding.html](https://incubator.apache.org/guides/branding.html) 规定 Podling 完成代码导入后**须**称 `Apache Podling-Name (Incubating)`（附免责声明与新闻稿审查）；② 毕业后**严禁将 ASF 羽毛放入项目 Logo**，网站视觉完全自由（*“free to use any look and feel”*），无 `core` 视觉继承。 | 纠正 `04` §7：Apache 属「强命名绑定 + 显式免责 + 零视觉强制」，不可佐证毕业继承 `core` 视觉。 |
| **GOV.UK Design System**：「规则写成可测试断言；原则极短（Start with user needs）统领全部；主要是 UI 系统，非品牌系统」（`02` L10、L40） | ⚠️ 部分准确 | “1. Start with user needs”出自 **Government Design Principles**（GDS/CDDO 2012 发布，2025.4 更新至 11 条含环境影响，[gov.uk/guidance/government-design-principles](https://www.gov.uk/guidance/government-design-principles)），范围大于 Design System。[design-system.service.gov.uk/](https://design-system.service.gov.uk/) 首页亦明示其承载 **2025 年 6 月 GOV.UK 品牌焕新**的样式落地（Header/Crown/色板/字体），并非无品牌 UI。 | 区分「Government Design Principles（原则层）」与「GOV.UK Design System（承载品牌视觉与组件的交付层）」。 |
| **GNOME HIG / KDE HIG**：「区分 HIG 与品牌资产——印证品牌≠UI」（`02` L14、L39；`04` §9） | ✅ 准确（补注 KDE 差异） | [developer.gnome.org/hig/](https://developer.gnome.org/hig/) 限于 GTK4/Libadwaita 应用 UX；商标与资产在 [foundation.gnome.org/legal-and-trademarks/](https://foundation.gnome.org/legal-and-trademarks/)（GNOME®/GTK®/Flatpak®/Flathub®）。[develop.kde.org/hig/](https://develop.kde.org/hig/) 专注应用交互，品牌资源在 [community.kde.org/Promo/Guidance/Branding](https://community.kde.org/Promo/Guidance/Branding)（细微差异：KDE 注明 Breeze 色板与图标可复用于宣传）。 | 保留为正面例证，补注 KDE 色板/图标跨界复用的软边界。 |
| **GitLab Brand/Handbook**：「公开手册式治理；价值观以行为表达；手册体量过大」（`02` L12、L38） | ✅ 准确（补 Pajamas 与新版原则） | [handbook.gitlab.com/handbook/marketing/brand-experience/](https://handbook.gitlab.com/handbook/marketing/brand-experience/) 与 [handbook/values/](https://handbook.gitlab.com/handbook/values/)（单页超 100KB）证实公开手册体量。`values/` 已从 CREDIT 演进为 4 条 **Operating Principles**（Speed with Quality / Ownership Mindset / Customer Outcomes / Culture of Excellence，保留 Acknowledging CREDIT），延续 “What this looks like:” 行为条款。另 [design.gitlab.com/](https://design.gitlab.com/)（Pajamas）同站并列 **Brand** 与 **Product**。 | 保留经验，补充 Operating Principles 演进及 Pajamas 同站分栏结构。 |
| **Rust / Ferris**：「吉祥物社区二创许可；Logo 变体社区演进；商标与社区共存」（`02` L18、L36；`04` §9） | ❌ 错误（混同产权且漏 2023 危机） | ① **Ferris**（[rustacean.net/](https://rustacean.net/)）是 Karen Rustad Tölva 创作并以 **CC0 1.0** 释入公有领域的**非官方吉祥物**，不归 Rust Foundation，不在 [rustfoundation.org/policy/rust-trademark-policy/](https://rustfoundation.org/policy/rust-trademark-policy/) 清单中（仅含 Rust/Cargo 文字标与两枚官方 Logo，后者版权 CC-BY 但受商标约束）。② 2023.4 草案因过度收紧 crate 名、域名、改色与社区活动遭强烈抵制，经与 Leadership Council 重写并于 2024.11 公示定稿现行政策，放行 crate 名、免费 meetup 与非商小范围周边`[修订过程因两篇官博 404，由现行政策原文 + 多源检索证实]`。 | 拆开重写：Ferris 是「剥离商标权、以 CC0 吉祥物承接社区二创」范例；Rust 政策作「草案过严引发社区抵制→回退修订」的警示案例。 |
| **Python (PSF)**：「吉祥物社区二创；Logo 变体社区演进；缺少统一规范致碎片化」（`02` L18） | ❌ 错误 | Python 无吉祥物二创机制；PSF 早在 2006/2007 即出台统一且本身 **CC0 开源**的 [PSF Trademark Usage Policy](https://www.python.org/psf/trademarks/)（被 Rust、Matrix 借鉴），分三类（文字标 / 未改 Logo / 衍生 Logo），允许非商用户组、会议与自由工具用有区分度的衍生标，商业衍生标或单纯改色改字须书面审批。 | 移出「缺少规范」行，改列为「文字/原标/衍生标清晰分界的经典开源商标母本（CC0）」。 |
| **Blender**：「吉祥物社区二创；Logo 变体社区演进；缺少统一规范」（`02` L18） | ❌ 错误（事实相反）`[低置信度·主站 403]` | `blender.org/about/logo/` 返 403；多方检索交叉核实：Blender Foundation 执行严格零改标政策（图形+文字须完整，禁改色改形或拼接，第三方仅作次级展示），并另发「Community Badges」供教程/视频创作者使用，分流官方 Logo 误用。 | 移出「社区二创/碎片化」行，改列为「严控主标 + 另发 Community Badge 分流」对照。 |
| **OpenStreetMap (OSMF)**：「Logo 变体社区演进留痕；缺少统一规范致碎片化」（`02` L18） | ⚠️ 部分准确（后半句错） | [osmfoundation.org/wiki/Trademark_Policy](https://osmfoundation.org/wiki/Trademark_Policy)（2018.1 通过，衍生自 Wikimedia 与 Collaborative Mark Policy，CC BY-SA 3.0）结构完备，绝非缺规范。**§3.5** 明文允许开源 OSM 工具与地方分会/用户组用 remixed logos，商业周边（须披露捐款比例）、域名、筹款、公司名（仅限获批 Local Chapter）须许可。 | 删「缺少规范致碎片化」，肯定其为基于 Wikimedia 模板的结构化政策及 §3.5 Remix 机制。 |
| **Signal / Tor Project / Let's Encrypt / EFF**：「价值观作拒绝约束外观；极简高辨识符号」（`02` L15、L38） | ⚠️ 部分准确（过度投射） | ① **Signal**（[signal.org/brand/](https://signal.org/brand/)，2024.11 更新）仅给留白（0.5x）、最小尺寸（26×26px）、Do/Don't 及 AGPLv3 与商标隔离；② **Tor**（[torproject.org/about/trademark/](https://www.torproject.org/about/trademark/)，2025.2 更新，含 Tails）以用户匿名防伪为由严控商标，豁免学术论文标题；③ **Let's Encrypt** 归 **ISRG** 政策（[abetterinternet.org/trademarks/](https://www.abetterinternet.org/trademarks/)，与 Prossimo/Divvi Up 共享，Logo 用 CC BY-NC 4.0 + 商标双约束），防商业捆绑误导；④ **仅 EFF** 在 [EFForg/design styleguide.md](https://raw.githubusercontent.com/EFForg/design/master/styleguide.md) 明文自托管开源字体防追踪，[EFF 商标政策](https://www.eff.org/pages/trademark-and-brand-usage-policy) 捍卫批评讽刺权（点名 `@EFF_sucks` 合法）并设 50 件赠品上限与 OS 打包审计权。 | 收敛为「高安全/隐私项目商标核心功能是防伪与反捆绑（Signal/Tor/ISRG）；EFF 是少数将反追踪（自托管字体）与言论自由直接写入品牌与商标规范的样本」。 |
| **Creative Commons**：全球网络 / Chapters & Affiliates 与品牌使用（`04` §9） | ⚠️ 部分准确（架构迭代） | CC 已从旧 Affiliate 转为 CC Global Network（CCGN）下 **Chapters**，近年在 [network.creativecommons.org/](https://network.creativecommons.org/) 转为开放加入的 **Global Community**。[creativecommons.org/policies/](https://creativecommons.org/policies/)《Chapter Logo Policy》规定每分会限 1 枚分会 Logo、保留 CC 原标、**须报 `legal@creativecommons.org` 批准**、所有权归 CC 且可单方随时撤销；商标政策另规定改色对比度 ≥ 3:1，修改协议文本即失 CC 商标权。 | 更新术语（Chapters / Global Community），明确分会 Logo 属强制审批 + 权归总部 + 可撤销，不进免审批 `derived`。 |
| **红十字 / 红新月标志**：「保护性使用 vs 指示性使用（日内瓦公约/ICRC）」（`04` §9） | ⚠️ 部分准确（法律类比易误导） | 1949《日内瓦公约》与 1991《标志使用条例》区分 **Protective use**（战时大尺寸纯图形无文字，滥用属战争罪）与 **Indicative use**（平时小尺寸+国家红会名，表隶属运动）`[低置信度·ICRC 条约库为 JS 壳页，由检索核实]`。但该标志受国际条约与国内刑法/特许法保护（《巴黎公约》6ter 禁注商标），其 indicative use 仅限运动法定成员，**不同于**商标法允许第三方合法提及的 nominative fair use。 | 保留其视觉分级启发，明示其属国际人道法特权体制，不可混同商标法名义合理使用。 |
| **Ford Foundation (Pentagram)**：Pentagram 重塑、三类受众语气与影像伦理（`02` L16） | ❌ 错误（设计方张冠李戴） | Pentagram 未重塑福特基金会（`pentagram.com` 仅有一本含 Darren Walker 序言的画册提及）。2023 年重塑由 **Hyperakt** 主导（前次更新在 2008 年，[hyperakt.com/work/ford-foundation](https://hyperakt.com/work/ford-foundation)），文案伙伴 Reed Words、无障碍伙伴 The Constellation Collective。核心策略确为 *“cedes the spotlight to grantees”*（将聚光灯让渡给一线受资助方）及无障碍内置，但未公开「三类受众语气切换」手册。 | 将 `Pentagram` 改为 **`Hyperakt（2023）`**，借鉴点改为「资助方退后让渡聚光灯给受资助方 + 品牌无障碍内置」。 |
| **MSF / Greenpeace**：各国办公室分支与人文影像伦理（`02` L16；`04` §9） | ✅ 准确（补许可实质） | **MSF**（[msf.org/how-we-are-run](https://www.msf.org/how-we-are-run)）：28 个独立法律协会、5 个行动中心（页面另列 7 个 Operational Directorates）、26 分部与 16 分支，由瑞士 MSF International 守护身份；近年强化患者尊严、未成年匿名、知情同意与禁商售患者照准则`[影像细则由检索核实]`。**Greenpeace**（[greenpeace.org/.../structure/](https://www.greenpeace.org/international/explore/about/structure/)）：荷兰 Greenpeace International 持有全球商标，经**正式辖区许可协议**授权 25 个独立国家/区域组织（NRO，覆盖 50+ 国）并与审计/议程一致性挂钩。 | 保留架构与影像伦理参考，注明二者均靠正式授权/章程约束，非免审批衍生。 |
| *（附带核实）* **Ubuntu / Canonical**：社区叙事与「授权条款碎片化」（`02` L13） | ⚠️ 部分准确 | [ubuntu.com/legal/intellectual-property-policy](https://ubuntu.com/legal/intellectual-property-policy) 由 Canonical Ltd 集中持有 Ubuntu/Kubuntu/Xubuntu/Juju 等商标与 trade dress，条款统一而非碎片化；修改重分发须剥离商标重编译或付费许可，社区享非商倡导例外；[design.ubuntu.com/](https://design.ubuntu.com/) 同站整合品牌与 Vanilla CSS。 | 改为「商业公司集中持标、严控修改重分发，社区仅享非商倡导例外」。 |

---

## 3. 补充一线技术向/公益性案例表（B，15 例）

| 组织 | 类型 | 品牌架构要点 | 品牌/产品 DS 是否分家 | 授权与商标机制 | 一手/核实 URL |
|---|---|---|---|---|---|
| **Open Source Initiative (OSI)** | 开源标准与认证公益组织（501(c)(3)） | 主品牌 + **认证徽章态**（`OSI Approved Open Source License®`），钥匙孔标象征解锁源码 | 无独立产品 UI DS | 促进 OSI 认证许可的站点/活动免书面审批，须带 `®`、归属声明并回链官网；混装非认证许可、域名及周边须书面许可；违规 10 日内整改 | [opensource.org/trademark-guidelines](https://opensource.org/trademark-guidelines) |
| **Software Freedom Conservancy (SFC)** | 开源财政托管公益组织（501(c)(3)） | **纯财政托管型 House of Brands**：替成员项目（Git/Wine/QEMU/OpenWrt 等）持标维权，项目品牌完全独立 | 无统一产品 UI DS（项目自治） | 以 Git 为例：SFC 持有 `Git` 商标，§2.4 明文**不授 SFC 自身商标权**；区分实质未修改与衍生软件、禁混成词（`Gitalicious`），书面豁免历史协议方（GitHub/GitLab） | [sfconservancy.org/members/services/](https://sfconservancy.org/members/services/) ; [git-scm.com/about/trademark](https://git-scm.com/about/trademark) |
| **OpenSSF** | LF 旗下开源安全基金会 | **阶段阶梯背书架构**：Sandbox 禁挂父标/禁叫 `OpenSSF X`；Incubating 可挂父标仅称 `OpenSSF Incubating Project`；Graduated 方可冠名 `OpenSSF X`；另设 Best Practices 三级徽章 | 无产品 UI DS | 入驻经 LF IP 尽调；归档后商标仍由 OpenSSF/LF 托管（维护者可申请转回）；总纲承接 LF 商标政策 | [ossf/tac project-lifecycle.md](https://raw.githubusercontent.com/ossf/tac/main/process/project-lifecycle.md) |
| **Digital Public Goods Alliance (DPGA)** | 多利益方数字公共品联盟（UN 关联生态） | 联盟主品牌 + **DPG 认证标准徽章**（通过 9 项 DPG Standard 指标入库 DPG Registry 后可展示） | 无产品 UI DS | 认证绑定持续合规（开源许可、隐私、Do No Harm、对齐 SDG），属可审计合规徽章态，非隶属背书 | [digitalpublicgoods.net/digital-public-goods](https://www.digitalpublicgoods.net/digital-public-goods) |
| **Code for America** | 美国公民科技公益组织（501(c)(3)） | 曾采用总部 + Brigade 志愿分会体系；**2023 年退场/转型 Brigade 体系**（转向独立联盟），为分会治理成本过高时收缩的案例 | 有历史样式指南，无公开全产品 UI DS `[低置信度·主站 403]` | 总部集中持标；分会退场后地方独立组织须解除官方分会绑定 `[低置信度·主站 403，检索证实]` | `codeforamerica.org/news/evolving-our-volunteer-ecosystem/` *(403 阻挡)* |
| **mySociety** | 英国公民科技慈善组织 + 商业子公司双实体 | **母品牌 + 多独立产品品牌**（FixMyStreet / WhatDoTheyKnow / TheyWorkForYou / WriteToThem / Alaveteli）+ 全资商业子公司 **SocietyWorks** | 无公开独立 UI DS（Press 页统一分发 Logo） | 慈善主体与商业子公司品牌硬切割；另附数据使用伦理声明（反对拿 FixMyStreet 报修数据做地区排名羞辱） | [mysociety.org/press/](https://www.mysociety.org/press/) |
| **Open Knowledge Foundation (OKFN)** | 开放知识与数据国际公益组织 | 总部 + 全球地方网络/分会 + 旗舰开源软件（CKAN） | 无公开独立 UI DS `[低置信度·子页 404]` | 以品牌指南与商标/IP 政策约束网络与资产 `[低置信度·子页 404，检索核实]` | `okfn.org` *(子页 404)* |
| **Internet Archive** | 美国公益数字图书馆（501(c)(3)） | 母品牌（柱廊徽标）+ 子品牌（Wayback Machine / Open Library） | 无公开独立 UI DS `[低置信度·条款页连接重置]` | 虽开放公有领域馆藏，但名称与标识仍受商标保护，遵循名义合理使用与反误导原则 `[低置信度·连接重置，检索核实]` | `archive.org/about/terms.php` *(连接重置)* |
| **Mastodon GmbH** | 去中心化开源社交软件非营利实体（德国） | 单旗舰软件品牌 + **去中心化第三方实例节点** | 无公开独立第三方 UI DS | 2026.8.12 新政策：禁第三方服务器在顶/二级域含 Mastodon（仅许三级子域 + 强制免责，2026.5.13 前存量豁免）；限免改标修改阈值（开关/微调/翻译/修 bug）；**10 工作日未批视为拒绝**；专属纽约法院管辖 | [joinmastodon.org/trademark](https://joinmastodon.org/trademark) |
| **The Matrix.org Foundation** | 英国 CIC 公益基金会（与 Element 剥离） | **协议标准基金会**：基金会持协议与核心项目商标，商业方（Element 等）独立品牌 | 无公开统一产品 UI DS | 2026.3 v1.0.0 政策（综合 Mozilla/PSF/Rust）：商标权**强绑 Matrix 官方协议规范兼容性**；以 Matrix 标识为主卖点的商业周边可能收版税；免费 meetup 放行 | [matrix.org/legal/trademark-policy/](https://matrix.org/legal/trademark-policy/) |
| **Debian（SPI 托管商标）** | 社区民主治理开源操作系统 | **双 Logo 分轨**：`Open Use Logo`（红漩涡，LGPL-3+ / CC-BY-SA-3.0）供社区自由用；`Restricted Use Logo`（瓶上漩涡）限官方构建与成员非营利服饰 | 无统一前端 UI DS | 外部财政托管方 **SPI** 持标、Debian 管理；允许免审批制作售卖商业周边（建议如实披露捐款比例），禁用于公司/产品/域名 | [debian.org/trademark](https://www.debian.org/trademark) ; [debian.org/logos/](https://www.debian.org/logos/) |
| **Ubuntu / Canonical** | 商业公司主导开源发行版 + 社区风味 | 主商业品牌（Canonical）+ 旗舰 OS（Ubuntu）+ 社区风味（Kubuntu/Xubuntu/Edubuntu 等，商标全归 Canonical） | **同站分栏**：`design.ubuntu.com` 并列 Brand 与 Vanilla CSS | Canonical IP Policy（CC-BY-SA 3.0 UK）：未改版可自由分发；修改重分发须剥离商标重编译或付费获证；禁未授权 `*buntu` 派生名与域名；允许非商倡导 | [ubuntu.com/legal/intellectual-property-policy](https://ubuntu.com/legal/intellectual-property-policy) ; [design.ubuntu.com/](https://design.ubuntu.com/) |
| **Kubernetes（CNCF 旗舰）** | CNCF 首个 Graduated 项目 | 独立项目视觉（舵轮 Logo + Phippy 吉祥物）+ **Certified Kubernetes 一致性认证** + **KCD** 区域会议特许 | 无统一产品 UI DS（有文档内容风格指南与 CNCF Artwork 18+ 变体） | Google 捐归 LF/CNCF；商业发行版跑通 **Sonobuoy** 并提 PR 获批方可用 `Certified Kubernetes` 标（年度更新）；KCD 须申请授权 | [cncf.io/certification/software-conformance/](https://www.cncf.io/certification/software-conformance/) ; [cncf.io/kcds/](https://www.cncf.io/kcds/) |
| **Sovereign Tech Agency (STA)** | 德国联邦公共数字基础设施资助机构（SPRIND 子公司） | **单机构母品牌 + 多计划子线**（Sovereign Tech Fund / Resilience / Fellowship / Standards / Challenge） | 无公开独立 UI DS | 资助方不收编被资助开源项目商标，仅按公共资助规范披露联邦议会/SPRIND 背书 | [sovereign.tech/about](https://www.sovereign.tech/about) |
| **The Turing Way** | 社区主导开源数据科学手册（Alan Turing Institute 发起） | 机构孵化、社区共治；以 **Scriberia 开放插画库**（Zenodo DOI，CC-BY 4.0）建立视觉签名 | 无独立软件 UI DS；文档风格与无障碍复用 **GOV.UK 无障碍指南** | 全书与插画统一 **CC-BY 4.0**（要求署名与 DOI），以开放插画体系与强制 alt-text 保持社区视觉一致 | [book.the-turing-way.org/community-handbook/style/](https://book.the-turing-way.org/community-handbook/style/) ; [style-figures/](https://book.the-turing-way.org/community-handbook/style/style-figures/) |

---

## 4. 商标政策骨架对照（C）与对 `docs/04` 模型的修正建议

### 4.1 开源/公益商标政策共同条款骨架（10 段）

综合 **Model Trademark Guidelines（MTG，Pamela Chestek 等起草，CC 开源范本）** `[原站超时，结构经检索与 Apache/Git/Debian 衍生实践核实]`、**SFC（Git）**、**Apache**、**Debian** 及本轮亲读的 **Wikimedia / OSMF / Mozilla / Rust / PSF / EFF / Matrix / Mastodon / LF** 共 13 份一手政策：

| 序号 | 标准条款模块 | 核心机制与一手代表 |
|---|---|---|
| 1 | **主体声明 + 版权/商标硬切割** | 明确持标法人与受保护清单（文字/图形/标语/trade dress）；声明开源代码与 CC 许可**不**授商标权（LF、Mozilla、Apache §6、CC、Mastodon、Signal）。 |
| 2 | **名义/描述性合理使用（Nominative Fair Use）** | 第三方（含商业公司）无需许可即可如实指称、评论、学术研究、声明兼容或来源（Apache、Wikimedia §3.5–3.6、PSF、EFF 明文保护 `@EFF_sucks`）。 |
| 3 | **免许可社区安全港** | 未修改或实质未修改分发（MTG/Git/Mastodon/Rust）、回链官网（Apache/LF/Debian/OSI）、免费社区 meetup（Wikimedia/OSM/Rust/Matrix）、个人/小范围非商周边（Wikimedia/OSM/LF/Tor/Rust/EFF ≤ 50 件上限）。 |
| 4 | **须书面许可/协议场景** | 商业周边售卖、募资活动、含商标域名（二/顶级域）、含商标公司/产品名、商业会议/影视书封、大幅修改版保留原名、官方分会与认证项目。 |
| 5 | **绝对禁止条款** | 混淆性近似命名或混成词（Git 禁 `Gitalicious`、Mozilla 禁 `*-fox/Moz-*`）、仿冒网站外观（Wikimedia §5.1/OSM §5.1）、抢注商标（OSM §5.4/CC）、贬损或违背使命。 |
| 6 | **分叉 / 修改 / 重新打包阈值** | ① 未修改/仅打包修 bug/翻译（可沿用文字标，EFF 附质量审计权）；② 功能分叉（**须改名去标**，仅可写 `based on X`）；③ 协议不兼容实现（Matrix 禁标）。 |
| 7 | **背书 / 生态 / 一致性认证徽章** | 独立于主标的生态徽章：`Powered by Apache`、`Certified Kubernetes`（Sonobuoy）、`OSI Approved`、`DPG Badge`、Blender `Community Badges`。 |
| 8 | **地方分会与质量控制（防裸许可）** | Wikimedia §1.4.2 & 目的说明 §3、CC Chapter Logo Policy、OSMF、Greenpeace 均指出：持标人须监控被许可方质量以防裸许可（naked licensing）致商标失效，官方分会须签协议、服从约束且可撤销。 |
| 9 | **周边与募资透明度** | Wikimedia §3.2/3.3 禁免许可社区活动借标募资；OSMF §4.5 单列 Fundraising 须许可；Wikimedia §4.6、OSM §4.4、Rust、Debian 要求商业周边如实披露捐款比例。 |
| 10 | **治理、举报、撤销与审批 SLA** | 统一举报邮箱（PSF/Rust 要求社区勿私下追责）；保留撤销权；**审批超时 = 默示拒绝**（CNCF/Mastodon）；另设低摩擦通道（Wikimedia Quick License、EFF 打包先报备后审计）；重大修订公示 30 天（Wikimedia/OSM）。 |

---

### 4.2 对 `docs/04` 五态与继承深度模型的 7 项纠错建议

1. **§2 决策树将「名义合理使用」误判为 `derived + 衍生标记`**
   - 旧路径会把评测文章、兼容声明或分叉 README 里的 `based on X` 判进 `derived` 并要求 `core` 继承，侵犯 nominative fair use。
   - **建议**：顶层先切 **`0 态：referential / nominative`**，直接放行且不进品牌继承深度。
2. **`derived` 混装官方分会与粉丝二创并设为免审批，构成裸许可风险**
   - 所有核实的成熟网络（Wikimedia 185 附属、CC Chapters、OSMF、Greenpeace 25 NRO、MSF 28 协会）对地方分会均签协议+质控+可撤销；免审批二创靠的是独立开放资产（Debian Open Use Logo、Wikimedia Community Logo、CC0 Ferris）。
   - **建议**：拆为 **`affiliated`**（签协议 + 质控 + 可撤销，`core`）与 **`community-open`**（免审批，强制用独立社区开放标或 CC0 吉祥物）。
3. **缺「认证 / 生态徽章态（`badged / certified`）」**
   - `Powered by Apache`、`Certified Kubernetes`、`OSI Approved`、`DPG Badge`、`OpenSSF Best Practices Badge` 均不属 `endorsed`/`cobrand`/`derived`。
   - **建议**：新增 `badged`，继承深度 `none`，区分自声明型与测试/审计授权型（失格撤销）。
4. **未区分「实质未修改分发」与「功能修改分叉」**
   - **建议**：在商标政策层单设代码衍生矩阵——实质未修改可沿用原文字标；功能分叉强制 `independent`（仅许 0 态 `based on X`）。
5. **§7 生命周期将「法律托管/背书命名」与「视觉继承」强绑定，反事实**
   - CNCF 入沙即移标挂页脚且毕业仍零视觉继承；Apache 孵化即冠名 `Apache X (Incubating)` 且毕业视觉完全自由；OpenSSF 按阶段解锁父标与命名但不管项目色字；CNCF/OpenSSF 归档仍托管商标防抢注。
   - **建议**：解耦为两根正交轴；`endorsed` 拆为视觉直属（`core`/`full`）与伞状 House of Brands（`none`）；归档保留托管防抢注、收回活跃标签。
6. **缺「商业周边」与「募资」横向闸门**
   - **建议**：在实体态之外叠加横向用途闸门——非商自用和小额赠品（如 ≤50 件或成本价）可走安全港，商业周边与募资一律须书面许可并披露捐赠比例（参考 Wikimedia §4.6 / OSM §4.4 / Rust）。
7. **§4 审批 SLA 缺「超时默示拒绝」与「Quick License」双通道**
   - **建议**：`04` §4 只写了「SLA 建议 5 个工作日」，须写明超时未复 = 默示拒绝（CNCF/Mastodon），并对高频公益协作设自助报备 + 事后抽查/撤销通道。

---

## 5. 组织形态 → 品牌架构经验统计（D）

> 统计口径：**N = 35** 个技术向/公益性组织（A 组 20 个 + B 组 15 个；红十字 ICRC 属国际人道法条约体制，单列不入分母）。31 个一手亲读，4 个（Blender、Code for America、OKFN、Internet Archive）因受阻结合检索归类。

### 5.1 组织形态与品牌架构分布（N = 35）

| 组织形态 | 数量（占 N=35） | 涵盖案例 | 主流品牌架构特征 |
|---|---|---|---|
| **多项目伞状基金会 / 财政托管型** | **9 / 35**（25.7%） | LF/CNCF、Apache、OpenSSF、SFC、Wikimedia、ISRG、GNOME、KDE、EFF | **9 家中 8 家**（除 EFF 为强母品牌+工具副标）采用 **House of Brands（独立项目视觉）+ 法律持标/命名或页脚背书**，无一强制托管项目继承母基金会色字。SFC 连母标都不挂，Apache 强命名弱视觉，OpenSSF 阶梯放开父标。 |
| **单旗舰技术项目 / 协议公益主体** | **9 / 35**（25.7%） | Rust、Python (PSF)、Blender、OSMF、Signal、Tor、Mastodon、Debian (SPI)、Kubernetes | **9 家全部**走单一核心主品牌；其中 **5 家**演化出主标严控 + 社区分流（Debian 双 Logo、Rust CC0 Ferris、Blender Community Badge、OSMF §3.5 Remix、PSF 非商衍生豁免）。 |
| **公益主体 + 商业实体双轨型** | **4 / 35**（11.4%） | Mozilla、Matrix.org、mySociety、Ubuntu/Canonical | **4 家全部**面对公益公信力与商业边界：Mozilla 2024 重塑解绑 Firefox；Matrix/Element 与 mySociety/SocietyWorks 均独立商业副品牌切割；Canonical 将开源品牌收归商业公司严控。 |
| **全球分会 / 联邦网络型公益组织** | **5 / 35**（14.3%） | Creative Commons、MSF、Greenpeace、Code for America、OKFN | **5 家中 4 家**（除 2023 退场 Brigade 的 CfA）靠总部单方持标 + 辖区协议审批 + 可撤销权维系；无一例对正式分会免审批。（Wikimedia、OSMF、KCD 另叠地方分会/活动层。） |
| **公共机构 / 资助方 / 认证联盟 / 开放知识库** | **7 / 35**（20.0%） | GOV.UK、Ford Foundation、OSI、DPGA、Internet Archive、Sovereign Tech Agency、The Turing Way | 资助方（Ford/STA）不收编受资助方品牌；认证联盟（OSI/DPGA）核心是合规徽章；GOV.UK 单一主品牌；The Turing Way 用开放许可插画库建识别。 |
| **纯开源商业企业（对照）** | **1 / 35**（2.9%） | GitLab | 单一强品牌 + 公开手册治理。 |

> **统计观察 1**：纯多项目伞状基金会/财政托管占 **9 / 35（25.7%）**；加上单旗舰项目基金会托管（8 家），采用「公益基金会持标 + 技术项目运营」的共 **17 / 35（48.6%）**。两类架构分野明显：前者普遍走独立视觉 + 轻量背书，后者走单一主品牌 + 社区分流资产。

### 5.2 品牌系统 vs 产品/UI 设计系统是否分家（N = 35）

| 形态分类 | 数量（占 N=35） | 具体组织 | 事实观察 |
|---|---|---|---|
| **未发布公开产品 UI 设计系统** | **26 / 35**（74.3%） | LF/CNCF、Apache、OpenSSF、SFC、Rust、PSF、Blender、OSMF、Signal、ISRG、CC、Ford、MSF、Greenpeace、OSI、DPGA、CfA、mySociety、OKFN、IA、Mastodon、Matrix、Debian、K8s、STA、Turing Way | 多数技术向/公益组织不维护独立产品 UI DS，品牌基础设施核心是 Logo/色字资产包 + 商标政策。 |
| **明确分家（独立站点/体系）** | **4 / 35**（11.4%，占 9 家有 UI DS 组织的 **44.4%**） | **Mozilla**（三层：品牌 / Protocol 官网 / Acorn 浏览器 UI）、**Wikimedia**（Meta Brand vs Codex UX）、**GNOME**（Foundation 品牌 vs HIG）、**KDE**（Promo Branding vs HIG，色板图标软复用） | 产品复杂、多端协作时趋向拆分；Mozilla 提醒营销官网 DS（Protocol）常为中间层。 |
| **同站分栏** | **2 / 35**（5.7%，占 9 家之 **22.2%**） | **GitLab**（Pajamas 分 Brand 与 Product，Handbook 管治理）、**Ubuntu/Canonical**（`design.ubuntu.com` 并列 Brand 与 Vanilla CSS） | 统一入口内划分职责边界，降低查找维护成本。 |
| **紧密耦合 / 轻量合一** | **3 / 35**（8.6%，占 9 家之 **33.3%**） | **GOV.UK**（Design System 承接 2025 品牌刷新）、**EFF**（`EFForg/design` 合一）、**Tor**（`styleguide.torproject.org` 合一） | 精简团队或单一公共门户下硬拆反而增加成本。 |

> **统计观察 2**：原文档「成功开源/NPO 几乎都把品牌与产品分家」属过度归纳。35 个案例中 **74.3%（26/35）** 无公开产品 UI DS；在维护 UI DS 的 9 家中，明确分站仅 4 家，另 2 家同站分栏、3 家合一。Brand Spine 剥离 UI 是合理的轻量化选择，但不应表述为所有成功案例的铁律。

---

## 6. 未能核实 / 被阻挡事项

以下 URL 在直接抓取中遇 403、连接重置、超时、404 或 JS 空壳，未做绕过，正文已标 `[低置信度]` 或以同源一手页补证：

| 目标组织 / 主题 | 尝试 URL | 阻挡 / 失败状态 | 处理与置信度 |
|---|---|---|---|
| **Blender Foundation** | `https://www.blender.org/about/logo/` | HTTP 403 | 多源检索核实核心规则（零改标、次级品牌、Community Badges），标 `[低置信度]` |
| **Code for America** | `https://codeforamerica.org/news/evolving-our-volunteer-ecosystem/` | HTTP 403 | 检索证实 2023 Brigade 转型，标 `[低置信度]` |
| **GitLab Trademark（独立法务页）** | `https://handbook.gitlab.com/handbook/legal/trademarks/` | HTTP 403 | 已亲读同站 `brand-experience/`（确认该页修订于 2024/07/03）与 `design.gitlab.com/`；法务细则未亲读 |
| **Mozilla Foundation About & 2024 官博** | `https://foundation.mozilla.org/en/about/`（403）；`https://blog.mozilla.org/en/mozilla/reclaim-the-internet-mozillas-rebrand-for-the-next-era-of-tech/`（404）；`https://mozilla.design/` & `https://acorn.firefox.com/latest/acorn`（JS 壳 ≤ 45B） | 403 / 404 / JS 壳 | 治理页、商标政策与 Protocol GitHub 已亲读；2024 JKR 重塑与 Acorn 定位经检索交叉核实，标 `[低置信度·未亲读 2024 官博]` |
| **Model Trademark Guidelines** | `https://www.modeltrademarkguidelines.org/` 及 `/home/`；`pchestek/ModelTrademarkGuidelines`（404） | 超时 / 404 | 经检索及衍生一手政策（Git/SFC、Apache、Debian）还原条款骨架，标 `[低置信度·原站超时]` |
| **ICRC 日内瓦公约第 44 条与标志页** | `https://ihl-databases.icrc.org/en/ihl-treaties/gci-1949/article-44`（48B JS 壳）；`https://www.icrc.org/en/law-and-policy/emblems-humanity`（404） | JS 壳 / 404 | 经 ICRC 站内检索核实 protective vs indicative use 与 1991 条例定义，标 `[低置信度·未亲读法条原文]` |
| **Tor Styleguide** | `https://styleguide.torproject.org/` | TLS 连接关闭 | 已亲读 2025.2 更新的 `torproject.org/about/trademark/`；视觉页细节据检索核实 |
| **OpenSSF 视觉品牌页** | `https://openssf.org/brand-guidelines/` | TLS 连接关闭 | 已亲读 GitHub `ossf/tac/process/project-lifecycle.md`（阶段命名与 Logo 权限已一手证实）；视觉色字未亲读 |
| **Internet Archive 条款页** | `https://archive.org/about/terms.php` | TLS 连接关闭 | 架构与商标据检索核实，标 `[低置信度]` |
| **Red Hat 商标页** | `https://www.redhat.com/en/about/trademark-guidelines` | TLS 连接关闭 | 未亲读 Red Hat 商标原文，本报告仅核实 Ubuntu/Canonical 一手页 |
| **OKFN 品牌/关于页** | `https://okfn.org/en/about/`、`https://okfn.org/about/`、`https://okfn.org/brand/`、`https://okfn.org/en/about/brand/` | HTTP 404 | 未获品牌指南直链；概况据检索核实，标 `[低置信度]` |
| **Rust 2023/2024 修订历程官博** | `rustfoundation.org/media/trademark-policy-draft-revision-available-for-feedback/` 等 | HTTP 404 | 现行 `rustfoundation.org/policy/rust-trademark-policy/` 与 `rustacean.net/` 已亲读；2023.4 争议与 2024.11 时间线经检索交叉核实 |
| **Wikimedia 部分 Meta 子页** | `meta.wikimedia.org/wiki/Brand/Visual_identity_guidelines`、`Brand/Affiliate_logo_guidelines`、`wikimediafoundation.org/news/...` | 404 / 连接关闭 | 核心 6 篇一手页（`Brand`、`Policy:Trademark_policy`、`Wikimedia_movement_affiliates`、`2030_movement_brand_project`、`Community_open_letter_on_renaming`、`Communications/Sound_Logo`、`Codex`）均已亲读 |
