# 05 · 维护已有结构化余料台账

> 仅用于明确维护 `residue.json` 的任务。一般项目见 [余料工作说明](../skills/brand-triage/SKILL.md)，不要求台账、门禁或逐项问答。下文的真源指索引内记录的规则，原件与无法结构化的条件另存并保持追溯。
> 前提：核心品牌系统已建立（`tools/triage.py gate` 通过）。
> 目标：为未归档材料确定去处，查漏优先核对实物。没有企业文化材料不算缺口。

## 0. 为什么要分两遍

| 第一遍：蒸馏（docs/03） | 第二遍：余料分流（本文） |
|---|---|
| 提取有依据的设计规则与不变量 | 处理其余规则、配方、治理与资产 |
| 宁缺毋滥，只收最硬的 | 逐条清点，**不允许默默消失** |
| 区分观察/建议与已确认决定 | 核心不得带 `inferred` 进入第二遍 |
| 产出 `brand.json` 核心 | 产出台账 `residue.json` + 增量写入 `brand.json` |

两遍分开的原因：第一遍若全盘接收，核心会被草稿噪声带偏；第二遍若无稳定核心，归层就缺乏可追溯的锚点。

## 1. 总流程

```mermaid
flowchart TD
  G["Gate 门禁: 核心已确立?"] -- 否 --> FIX["只解决当前规模与阶段需要的缺口"]
  G -- 是 --> P1["1 清点 init: 拆片段 + 预分类 + 识别已覆盖"]
  P1 --> P2["2 快速分流: 确认覆盖 / 丢噪声 / UI 信号检查后转存"]
  P2 --> P3["3 精分: 拆 → 清洗 → 归层 (逐条, 每批≤5)"]
  P3 --> P4["4 内部查漏: 从原件和决定核对适用项"]
  P4 --> P5["5 回归: validate + verify + 按变更核对签字"]
  P5 --> P6["6 导出: 下游待办 + 余料报告 + 未决项台账"]
  P3 -. 触及 L0/L1 .-> RS["核心变更: 按规模与阶段确认"]
  P3 -. 与核心矛盾 .-> CF["conflict: 留给品牌方裁决"]
```

## 2. 去处（每个片段都有明确归宿）

| 去处 | 含义 | 动作 |
|---|---|---|
| **L0 意图** | 信念/拒绝/受众/个性/差异 | `place`（**触及核心**，需复签） |
| **L1 原则** | 取舍方法 | `place`（同上） |
| **L2 规则卡** | 色/字/标识/影像/语气…… | 清洗后写入 `identity.*` → `place` |
| **L3 配方** | 媒介组合 | 写入 `expression` → `place` |
| **L4 治理** | 授权/商标/无障碍/决策/版本 | 写入 `governance.*` → `place` |
| **architecture** | 实体/生命周期/流程 | 写入 `architecture.*` → `place` |
| **assets** | 色板/字体/标识文件 | 写入 `assets.*` → `place` |
| **下游转存** | 有价值但**不属品牌**：UI/UX → `product`；编辑/出版/引注/Diátaxis → `editorial`；CoC/安全/法务/财务/运营 → `ops` | `park --to product\|editorial\|ops` |
| **丢弃** | 噪声/重复/历史叙述 | `drop --why …` |
| **已覆盖** | 核心已有等价表述 | `confirm` |
| **冲突** | 与核心矛盾 | `conflict`（不由代理裁决） |

> **下游转存**：UI/UX 内容不属品牌规范，但也不直接销毁，而是导出为 `downstream-product.md` 交产品设计系统；品牌规范仅通过 `exports_to_product` 单向供给。

## 3. 各阶段细则

### 阶段 G · 门禁
通过条件：`validate.py` 无错误、无 `inferred` 信念/原则、按规模核对签字与实体。L0/L1 可为空；solo 不要求实体架构，候选无需假签字。未通过时说明具体原因，不进入第二遍。

### 阶段 1 · 清点（`init`）
- 按标题与句号拆为**片段**，各赋 ID 与 `section`。
- 预分类 6 桶（BRAND/INTENT/UI/NOISE/OTHER/UNSORTED），**仅为建议，非最终结论**。
- 与核心做 token 重合度比对，≥ 70% 标为「疑似已覆盖」。

### 阶段 2 · 快速分流（三扫）
1. **确认覆盖**：集中审看疑似覆盖项，误判的 `reopen`。
2. **丢噪声**：`drop --bucket NOISE`；丢前扫一眼，含价值观信号（如「我们相信设计是工作方式」）的先 `split` 取出。
3. **UI 转存**：先做**信号检查**，再 `park --bucket UI --signals-checked`。
   - 若规则在标志、插画或海报上也成立，且有原件或已确认原则支持，提取跨媒介特征作 L2 候选；组件参数留在产品说明。

### 阶段 3 · 精分（逐条，每批 ≤ 5 条）
1. **拆（`split`）**：复合句一句一事。
2. **清洗**：
   - 先写动作与条件，详细例外留在可查图注或附件；
   - 补 `test`：第三方无需询问即可判定；
   - 用 `source` 定位原件、样张或实测，或用 `why` 指向已确认原则；
   - 定 `tier`：去掉后品牌能否辨认？能 → `strong`/`flexible`；不能 → `invariant`（受 ≤ 8 预算约束）。
3. **归层**：将索引内规则写入 `brand.json`，再 `place --ref <ID>` 登记；原件与使用条件另留定位。
4. **预算检查**：用 `status` 查看规则余量。额度紧张时合并同条件下的重复决策，具体变体与工艺放进用例。

### 阶段 4 · 内部查漏（`blind` / `answer`）
目录（`catalog/blindspots.json`，经一手研究扩充至约 75 问、18 个域）覆盖社区/NPO/科技项目常见遗漏：头像/`maskable`/`forced-colors`、明暗色阶与印刷 ICC/防 Pantone 锁死、字体 SPDX/RFN 与 PDF 嵌入、Logo 禁 CC BY 与 REUSE 3.3、人像撤回同意与尊严红线、AI 确权与 C2PA、反暗黑模式门禁、外部标准引用优先级栈、PDF/UA & EPUB 无障碍、ISBN/ISSN/DOI/`CITATION.cff`、分会协议防裸许可、代码分叉与募资闸门、审批超时默示拒绝、steward 继任、RTL 禁镜像等。

规则：
- `triage.py blind` 默认 `--scope design`，`--scope governance` 另查治理项。solo 只查十二个核心项。目录供智能体核对，不要求用户逐项作答。
- 每问仅三种回应：
  - **补入**：答案写入 `brand.json` 后执行 `answer --placed <REF>`（REF 须已存在）；
  - **不适用**：`--na <理由>`（须写理由）；
  - **搁置**：`--defer <负责人>`（须指明负责人）。
- 有证据的设计问题由智能体自行核对，优先看实际图文与使用风险；即便目录标为 L0，也可引用相关作品规则或标不适用。涉及人的取舍或授权不得代答。

### 阶段 5 · 回归
`validate.py` 通过 · `triage.py verify` 通过 · 升版本（新增规则 = minor；改 invariant = major）· 改动已签内容时按规模和阶段复签并更新 `signed_by.date`。

### 阶段 6 · 导出（`export`）
- `downstream-product.md` / `downstream-editorial.md` / `downstream-ops.md`：三大下游自治系统转存清单，按原稿章节排序。
- `residue-report.md`：统计 · 归层映射 · 丢弃原因 · 冲突 · 盲区结果表（含搁置负责人）。

## 4. 完成定义（DoD）
1. 无 `open` / `suggest-covered` / `conflict` 片段。
2. 每个盲区均已补入、标不适用（带理由）或搁置（带负责人）。
3. `validate.py` 与 `verify` 均通过。
4. 版本已升；触及核心的已复签。
5. 已导出下游与余料报告；**搁置项已写入 `provenance.open_questions` 或治理文档，不留在聊天记录里**。

## 5. 交互纪律（给执行者，人或代理）
1. 根据原件与已确认记录自行处理有证据的项目，不逐条请人批准归类。
2. 只问影响方向的分歧，最多五问，附上选项、实物与后果。
3. **不静默改核心**：改动已签内容前先说明影响并取得确认。
4. **不裁决冲突**：只记录、对比，交品牌方决定。
5. **不虚构**：无来源内容不写成事实；推断标 `inferred`，不得进入核心 `why` 链。
6. 按需报告可复查的去向与缺口，统计数字不替代作品。
7. **允许留空**：不知道就 `defer`，写明负责人和日期即可。

## 6. 命令速查

```text
python tools/triage.py gate   brand.json
python tools/triage.py init   brand.json 稿件.md -o residue.json
python tools/triage.py next   residue.json -n 5
python tools/triage.py confirm residue.json --all
python tools/triage.py drop   residue.json --bucket NOISE --why noise
python tools/triage.py park   residue.json F019 F020 --to product
python tools/triage.py park   residue.json F050 --to editorial
python tools/triage.py park   residue.json --bucket UI --to product --signals-checked
python tools/triage.py split  residue.json F012 "子句一" "子句二"
python tools/triage.py place  residue.json F009 --ref COL-01 [--text 清洗后]
python tools/triage.py conflict residue.json F031 --with LOGO-01 --note 说明
python tools/triage.py blind  residue.json -n 5 [--area LOGO]
python tools/triage.py answer residue.json BS-LOGO-05 --placed LOGO-04 | --na 理由 | --defer 负责人
python tools/triage.py status residue.json
python tools/triage.py verify residue.json
python tools/triage.py export residue.json -o out/
```

## 7. 与总架构的对应
- 清洗后的规则入 **L2**；媒介组合入 **L3**；授权/商标/无障碍/决策入 **L4**；实体与流程入 `architecture`。
- 实体类盲区（分会、赞助、孵化）写入 `architecture.entities`，并复核继承深度与衍生标记。
- 按组织实际需要查阅 docs/04，不为凑满四个维度增设实体与审批。

## 8. 已知局限
- 预分类与覆盖度为**启发式**提示，不替代判断。
- 盲区目录是经验清单，非法律或伦理合规清单；涉及商标、版权与个人信息的条目须由专业人士确认。
- 签字与答案须能追溯到当前项目的确认记录，不能沿用其他项目的决定。

### 序位 3 分流出口补充

余料分流遇到可跨产品复用的 Web 设计语言、组件盒模型/变体映射、动效策略或反 AI Slop 边界时，优先路由至序位 3 交换面（`web_interaction` / `DESIGN.md` / `tokens.dtcg.json` / `components.manifest.json`）；仅将单一产品专有交互细节归入 `downstream-product`。
