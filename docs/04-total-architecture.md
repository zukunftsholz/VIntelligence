# 04 · 多实体组织架构参考

> 按项目实际关系查阅，不把参考政策当授权。solo 不必补齐组织矩阵或审批流程。工作入口见 [brand-spine](../skills/brand-spine/SKILL.md)。

遵循 [智能体工作架构](01-architecture.md)：任意带 Harness 的智能体都能从原件和用途开始。组织越大也不必先谈企业文化；先用作品验证设计，再按实际关系处理实体、资产、流程与生命周期。

## 1. 一张图看全貌

```mermaid
flowchart TD
  subgraph ROOT["品牌系统 Brand Spine · 规则预算按组织规模"]
    WORK["原件、使用场景与实测样张"]
    L0["L0 已确认意图（可选）"]
    L1["L1 已确认原则（可选）"]
    L2["L2 要素规则卡 (受 L4 反向准入闸门卡控)"]
    L3["L3 表达配方"]
    L4["L4 治理: 决策 · 四元许可与商标 · 有序外部标准栈 · 全局无障碍底线"]
    WORK --> L2 --> L3
    L0 -.-> L1
    L1 -.-> L2
    L4 -.反向可行性闸门.-> L2
    L4 -.管辖.-> L3
  end

  subgraph ENT["维度一 · 实体 (0 态法律兜底 + 7 态运作关系 × 正交视觉继承深度)"]
    S0["0 态 Referential: 法律名义合理使用 (直接放行, 无继承)"]
    M["Master 主品牌 (full)"]
    E["Endorsed 背书: 视觉计划(core) | 伞状项目 House-of-Brands(none)"]
    AF["Affiliated 官方分会/附属 (协议+质控+可撤销, core)"]
    BD["Badged 认证/生态徽章 (自声明/合规审计, none)"]
    CO["Community-Open 社区开放二创 (独立开放标/CC0 吉祥物, core/none)"]
    I["Independent 独立/分叉 (intent/none)"]
    C["Co-brand 联名/赞助 (并置锁定, none)"]
  end

  subgraph AST["维度二 · 资产与受限媒介生产档案 (只编译, 不发明)"]
    KIT["品牌工具包: 实际可用的标识变体、色阶与字族"]
    PROF["媒介生产档案: web(DTCG/CSS/文档主题) · print(PDF/X+ICC) · digital-pub(EPUB/PDF/UA) · tech-docs"]
    LIC["四元许可与商标政策 + REUSE 3.3 / SPDX 标注"]
  end

  subgraph PRO["维度三 · 流程 (4 条 + 双通道审批)"]
    REQ["许可申请(超时=默示拒绝) / Quick License 报备"]
    REV["年度审计与公开例外表"]
    RFC["公开变更提案 RFC"]
    ONB["新分会/新项目/志愿者上手"]
  end

  subgraph LIF["维度四 · 生命周期 (解耦: 法律托管/背书命名 vs 视觉继承)"]
    S1["提议"] --> S2["孵化"] --> S3["成熟/毕业"] --> S4["休眠"] --> S5["归档(保留托管防抢注, 收回活跃标)"]
  end

  subgraph DOWN["下游自治系统 (窄接口单向供给, 反向不回流)"]
    D1["product (UI/UX 设计系统)"]
    D2["editorial (编辑/出版手册)"]
    D3["ops (CoC/安全/法务/财务制度)"]
  end

  ROOT ==> ENT
  ROOT ==> AST
  ROOT ==> PRO
  ENT --- LIF
  PROF ==> D1
  PROF -.-> D2
  L4 -.3条窄接口.-> D3
  CO -. 社区创新与高频例外 .-> RFC
  RFC -. 经治理批准 .-> L2
```

> 传统出版物、Web 交互与公益合规的逐项归属见 [06-standards-and-media-boundary.md](06-standards-and-media-boundary.md)。

## 2. 维度一 · 实体：0 态法律兜底 + 7 态运作关系（正交解耦）

据 [R3](../research/R3-cases.md) 核实，法律背书/命名权与视觉继承深度彼此独立，官方分会也不能划入免审批衍生。实体模型因此拆为两根正交轴：
- **轴 A：关系态（`relation`）**——决定法律权限、命名与审批
- **轴 B：视觉继承深度（`inherits`）**——决定视觉与规则复用程度（`full` / `core` / `intent` / `none`）

### 0 态（决策树最顶层先切一刀）
- **`referential`（名义/描述性合理使用，Nominative Fair Use）**：任何第三方（含商业公司与批评者）如实指称项目、发表新闻/评测/学术论文/讽刺批评（参考 EFF 政策）、声明兼容（`<工具> for X`）或来源（`based on X`），**直接受法律保护，不进入品牌体系、无需审批、无继承深度**。

### 7 态运作关系表

| 关系 `relation` | 含义 | 命名模式 | 允许的视觉继承 `inherits` | 审批与治理 | 一手原型 |
|---|---|---|---|---|---|
| **master** 主品牌 | 根自身（全体系恰有 1 个） | `X` | `full` | — | 基金会 / 旗舰项目 |
| **endorsed** 背书 | 组织托管或运营的官方项目/计划 | `X Y`、`Apache Y` 或 `Y` + 页脚背书 | **`core`/`full`**（视觉直属计划）或 **`none`**（伞状 House of Brands） | 理事会 / 入驻流程 | 视觉计划；CNCF / Apache / OpenSSF 托管项目 |
| **affiliated** 官方分会/附属 | 获正式认可的地方分会、专题组、各国办公室 | `X <地区/主题>` | `core` | **必须书面协议 + 质控 + 可撤销**（防商标法裸许可） | Wikimedia 185 附属组织、CC Chapters、OSMF Local Chapters、Greenpeace NRO |
| **badged** 认证/生态徽章 | 第三方展示合规、一致或生态关联徽章 | 独立自有名 + 固定不可改徽章 | `none` | 自声明（Powered by）或测试/审计授权（到期可撤销） | `Powered by Apache`、`Certified Kubernetes`、`OSI Approved`、`DPG Badge` |
| **community-open** 社区开放二创 | 免审批的非商社区自发创作、免费 meetup、粉丝周边 | 不可冒充官方（禁 `Official`） | `core` 或 `none` | **免审批**，但**强制使用独立社区开放标或 CC0 吉祥物**（或明文划界的 Remix 池），不开放受限主标随意改造 | Debian Open Use Logo、Wikimedia Community Logo、CC0 Ferris、Blender Community Badges |
| **independent** 独立/修改分叉 | 独立运营的合作方、孵化前项目，或**功能修改的开源分叉（Fork）** | 完全自有名 `Y`（禁混淆词/混成词） | `intent` 或 `none` | 备案 / 无 | SFC 成员项目、剥离商标重命名的软件分叉 |
| **cobrand** 联名/赞助 | 双方品牌并置（联合活动、赞助露出） | `X × Z` | `none`（仅遵循并置锁定规则） | steward / 理事会 | Wikimedia §21 等权并置、联合会议 |

### 两条横向用途闸门（独立于实体关系）
1. **代码衍生与分叉矩阵**（MTG / Git / Ubuntu / Tor / Mastodon / EFF 共通红线）：
   - 未修改或仅 OS 打包/安全补丁/翻译（`substantially unmodified`）→ 可沿用原文字标（可附打包质量审计权）；
   - 功能性修改分叉或协议不兼容实现（Matrix 范式）→ **强制 `independent`**（彻底改名去标，仅保留 0 态 `referential` 文字声明 `based on X`）。
2. **商业周边与募资闸门**（Wikimedia §3.2/4.6 / OSMF §4.4–4.5 / Rust / EFF）：
   - 个人/小额非商赠品（如 ≤ 50 件或成本价分发）走社区安全港；
   - **任何商业周边销售、含商标域名注册与募资（Fundraising）一律须书面许可**，并强制如实披露收益捐赠比例。

### 决策树：「这个新使用场景算哪一态？」
```mermaid
flowchart TD
  U0{"仅用文字如实指称/评测/批评/声明兼容或基于 X?"} -- 是 --> R0["0 态 referential (法律合理使用, 直接放行)"]
  U0 -- 否 --> G0{"涉及商业周边、含商标域名或公开募资?"}
  G0 -- 是 --> PERM["触发横向闸门: 强制书面许可 + 捐赠比例披露"]
  G0 -- 否 --> A{"由主组织运营或正式托管?"}
  A -- 是 --> B{"共享视觉体系?"}
  B -- 是 --> EV["endorsed (inherits=core/full)"]
  B -- 否 --> EH["endorsed House-of-Brands (inherits=none, 仅命名/页脚背书)"]
  A -- 否 --> C{"代表地方分会/官方附属组织?"}
  C -- 是 --> AF["affiliated (必须签协议+质控+可撤销, inherits=core)"]
  C -- 否 --> D{"展示认证/生态关联徽章?"}
  D -- 是 --> BD["badged (inherits=none, 不可改徽章)"]
  D -- 否 --> E{"双方品牌并置(赞助/联办)?"}
  E -- 是 --> CB["cobrand (锁定并置规则, inherits=none)"]
  E -- 否 --> F{"非商社区二创/免费 meetup?"}
  F -- 是 --> CO["community-open (免审批, 须用独立开放标/CC0吉祥物)"]
  F -- 否 --> IND["independent (自有名, 仅可 0 态文字说明关系)"]
```

## 3. 维度二 · 资产与受限媒介生产档案

全部从根派生，**媒介档案只编译不发明**（标准栈见 [docs/06](06-standards-and-media-boundary.md)）：

| 资产 / 档案 | 内容 | 真源与分发形态 |
|---|---|---|
| **品牌工具包 Kit** | 标识全变体（参考 `cncf/artwork` 18+ 变体，必含单色 `currentColor`、`maskable` 安全区、社区开放标）、明暗色阶与 Lab/ICC 印刷色、开源字体（SPDX） | `brand.json` + Git 资产仓 + REUSE 3.3 / `REUSE.toml` |
| **`web` 生产档案** | CSS Custom Properties + DTCG 子集令牌包（配 Stylelint）、GitHub README 明暗双图、OGP/Manifest、Docusaurus/MkDocs/Hugo/Sphinx 主题覆写、反暗黑模式门禁清单 | 单向编译输出给 `product`（`hard` / `advisory` 两档） |
| **`print` 生产档案** | PDF/X-4/6 预检、绑定的 ICC OutputIntent（FOGRA51/52、CRPC6）、3mm 出血、K100 纯黑、ISBN/ISSN 槽位、第三方书封免责句 | 单向供给印厂与 `editorial` |
| **`digital-pub` & `tech-docs` 档案** | EPUB 3.3 + A11y 1.1、PDF/UA-1/2、DOI、`CITATION.cff`、CRediT 14 角色、TASL 署名、C2PA 凭证保留、外部文档指南栈 + 偏离表 | 单向供给 `editorial` 与文档仓 |
| **四元许可与商标页** | 标识（可撤销商标政策，禁 CC BY/CC0）、内容（CC-BY-4.0 + TASL，排除真人肖像）、字体（SPDX）、代码令牌（宽松 OSI） | `/trademark` + `/ip-policy` |

## 4. 维度三 · 流程：四条 + 双通道审批

| 流程 | 谁发起 | 谁决定 | SLA 与法律效力 | 产物 |
|---|---|---|---|---|
| **许可申请 / 例外** | 任何人 | steward | 常规申请建议 5–10 工作日，**超时未回复 = 默示拒绝**（对齐 CNCF / Mastodon）；高频公益协作（摄影赛、OS 打包）设 **Quick License 自助报备 + 事后抽查/撤销** 双通道 | 书面结论 + 公开例外表 |
| **年度审计** | steward | steward | 年度 | 一致性打分 + 外部标准版本复核 + 缺口清单 |
| **变更提案 (RFC)** | 任何人 | flexible 无需；strong 评审；invariant 与商标政策须理事会 | 重大修订三语/主语种公示 ≥ 14–30 天（参考 Wikimedia 30 天） | 语义化版本号 + 变更日志 |
| **上手 Onboarding** | 新分会/新项目/志愿者 | 自助 | — | 一页纸清单 + 工具包/主题包直链 |

## 5. 边界、双环与生命周期

### 5.1 多语言三拆
- **图形标志（Symbol）与照片**：不翻译，RTL 语境下**绝不水平镜像**（Wikimedia Codex BiDi）。
- **字标（Wordmark）与正文品牌词**：在 L2 `NAM`/`LOGO` 显式二选一——禁译 Term 型（Mozilla）或官方本地化字标并整体入商标保护型（Wikimedia）。
- 语言标签与日期/复数委托 L4 外部引用（IETF BCP 47 / Unicode CLDR）；HTML `dir`/`<bdi>` 归 `product`。

### 5.2 与周边系统的防火墙
- 品牌 → `product`（两档接口：`hard` / `advisory`）、品牌 → `editorial`（专名/偏离/商标边界）、品牌 ↔ `ops`（仅 L0 拒绝、L2 包容/诚实文案、L4 商标撤销 3 条窄接口）。详见 [06-standards-and-media-boundary.md](06-standards-and-media-boundary.md)。

### 5.3 项目经验与正式变更分开

智能体在项目内复验、更新或淘汰工作方法，无需组织审批；仅当改动涉及已签规则或授权时走相应治理流程。下图以采用 RFC 的组织为例。

```mermaid
flowchart LR
  subgraph TOP["制作与复验"]
    direction LR
    T1["用途与原件"] --> T2["实物试作"] --> T3["规则 L2"] --> T4["L3 配方与媒介档案"] --> T5["实体与渠道作品"]
    T5 --> REPLAY["反例复验与项目交接"] --> T2
  end
  subgraph BOT["自下而上 (演进)"]
    direction LR
    B1["社区开放二创 / 例外申请"] --> B2["公开例外表 + 年度审计"] --> B3["公开 RFC 公示"] --> B4["治理批准"]
  end
  T5 -.正式变更.-> B1
  B4 --> T3
```

### 5.4 维度四 · 生命周期（解耦：法律托管/背书 vs 视觉继承）

法律托管与视觉继承分列如下，给出**伞状多项目基金会**（参考 OpenSSF 阶梯 + CNCF 归档托管）与**直属视觉计划**两栏对照：

| 阶段 | 法律托管与命名/背书权限 | 关系态 | 视觉继承（直属计划 / 伞状项目） |
|---|---|---|---|
| **提议 Proposed** | 不得使用主品牌名与标识 | `none` | `-` |
| **孵化 Incubating** | 须附明确免责/孵化标签（OpenSSF：可挂父标称 Incubating；Apache：冠名加 `(Incubating)`；CNCF：入沙即移标挂页脚） | `endorsed` 或 `independent` | `intent` / `none` |
| **成熟 Graduated** | 解锁正式冠名或正式背书锁定 | `endorsed` | `core`（视觉直属） / `none`（伞状 House of Brands） |
| **休眠 Dormant** | 强制加注「不再积极维护」提示，停止新物料 | `endorsed` | 保持原状 |
| **归档 Archived** | **继续托管商标防第三方抢注**（CNCF/OpenSSF 实务），收回活跃/成熟度背书徽章，历史页面保留冻结声明 | `independent` / `none`（仅托管） | `none` |

## 6. 大型机构治理示例

- **健康度量**：遮名 5 秒识别率 ≥ 60%；年度随机 20 件物料 invariant 违反率 < 5%；对比度与 REUSE 自动校验通过率 100%；规则体量 ≤ 40 / invariant ≤ 8；例外率过高触发 RFC。
- **按需建设**：用样张核对不变量、对比度、色域与四元许可，再按实际的实体关系、分会协议、生产工艺和对外协作选择治理流程。`org` 正式投用时由设计者与品牌方双签，候选制作不以双签为前提。

## 7. 参考案例对照（经 R3 核实）

| 机制 | 核实参考 |
|---|---|
| 阶段阶梯解锁父标与命名 | **OpenSSF**（Sandbox 禁父标 → Incubating 挂父标 → Graduated 冠名）；归档仍由 OpenSSF/CNCF 托管商标防抢注 |
| 伞状项目 House of Brands | **CNCF**（入沙移标、页脚背书、独立视觉）；**Apache**（强命名 + 孵化免责 + 零视觉强制）；**SFC**（纯财政持标、绝不挂父标） |
| 官方分会协议（防裸许可） | **Wikimedia**（40 Chapters / 2 Thematic / 143 User Groups 均签协议）；**Creative Commons**（Chapter Logo 总部审批可撤销）；**MSF** / **Greenpeace**（正式辖区许可） |
| 社区免审批二创分流 | **Debian**（Open Use vs Restricted Use 双 Logo）；**Wikimedia** Community Logo；**Rust** 非官方 CC0 Ferris；**Blender** Community Badges |
| 认证/生态徽章态 | `Powered by Apache`、`Certified Kubernetes`（Sonobuoy）、`OSI Approved`、`DPG Standard` 徽章 |
| 视觉分级特例（非私法合理使用） | **红十字/红新月标志**（日内瓦公约国际人道法保护性 vs 运动内部指示性使用——**仅作视觉分级参考，不可混同商标法名义合理使用**） |
| 品牌/官网/产品分层 | **Mozilla**（三层：品牌 / Protocol 官网 / Acorn 浏览器）；**Wikimedia**（四层：Legal / Codex / MediaWiki / MoS）；**Red Hat**（四层+IBM 上游）；**GOV.UK**（Brand Print/Web 分视图 + 域名硬切） |
| 公开变更与共治 | **Wikimedia**（30 天公示 + 2020 社区否决改名）、**Rust**（2023 草案回退重写）、**Python PSF**（CC0 商标母本） |

## 8. 总纲
**从实物提炼可测试的规则，让组织治理解决真实的授权与协作问题，不把组织叙事当作设计的前置条件。**

### 5.3 序位 3 Web 交互栈与三端契约接口

在总架构中，跨产品 Web 交互契约（`web_interaction`、`DESIGN.md`、`tokens.dtcg.json`、`components.manifest.json`）位于 L2 品牌核心之外、下游产品系统之前，承接 Google Chrome MWG 基线与可选 `taste-skill` 反 Slop 约束，并作为 Human / Agent / Figma & Stitch MCP 双向互转的单一事实源接口。
