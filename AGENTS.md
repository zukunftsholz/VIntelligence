# AGENTS.md — VIntelligence · Brand Spine

> **原则：把复杂留给系统，把简单留给用户（Keep complexity in the system; leave simplicity to the user）。**
> 面向技术与公益项目、一人组织、开源社团及非营利机构的本地品牌规范框架（Frontify 规范门户与设计令牌层的轻量开源替代；海量摄影素材库外接对象存储/DAM，非技术自助套版交给 Figma/Canva 或由智能体按规范出稿）。

## 1. 智能体主导，四序位推进

先读 [skills/brand-spine/SKILL.md](skills/brand-spine/SKILL.md)。任意带 Harness 的智能体均可按此接手，直接做出可复用的设计规范与作品。框架提供经验与交付标准，不把现有工具的局限写成固定流程；调查、构思、制作与判断由智能体负责，确定性工具只做可核验的机械校验。

- **指令优先级**：`用户当轮显式要求 > 项目原件与人类确认 > AGENTS.md / SKILL.md > 外部协同技能（MWG / taste-skill）`。当轮若因规则停步，须指明命中的具体条款。
- **按风险分级推进**：可逆的本地编辑与实现细节直接采用合理假设推进，并在摘要中写明假设；涉及不可逆操作、对外发布、受保护脚手架改动，或影响作品走向、受限主标与权属签字的分歧，再停下请人拍板。

### 自然设计四序位

1. **序位 1 · 设计本身（Design & Form）**：有用途和材料即开工。先展示真实尺寸的选标、排字、配色、对比度或版面样张，再就会改变作品的分歧请人选择。
2. **序位 2 · 附着内涵（Attached Intent · 可选）**：仅记录人类看过作品后追加的取舍，或整理设计意图时沉淀出的原则。使命、愿景、价值观与品牌人格按需收录，缺失时直接跳过。
3. **序位 3 · Web 交互契约与体验基线（Web Interaction Stack）**：跨产品 Web 场景下，明确采纳的 Web 设计语言、框架/组件策略与动效物理性格，按需挂载 **Google Chrome Modern Web Guidance (MWG)** 与 **`Leonxlnx/taste-skill`**（可选协同技能，非硬依赖），守住意图（Intent）、感官（Sensory）、体验（Experience）与诚挚（Sincerity / 反 AI Slop）。冲突时按 `项目原件与人类确认 > MWG > taste-skill` 裁决。
4. **序位 4 · 权利与规章（Rights & Governance · 发布闸门）**：四元许可切割、受限主标保护、多实体架构与签字审批。`seed` / `candidate` 阶段不阻断设计探索，在 `pilot` / `active` 投用或显式运行 `--release-check` 时作为发布门禁生效。

### 全程三重友好性（Human · Agent · Figma / Stitch MCP）

- **人类可读**：实物样张优先，`DESIGN.md` 用直述短句与正反例表达，少套话。
- **Agent 可用**：主入口极简、按需渐进式披露，数值与契约可机检。
- **Figma / Stitch MCP 双向无损互转**：采用单一事实源分治——`tokens.dtcg.json`（W3C DTCG + 语义别名 + Light/Dark 模式 + Figma 变量元数据）、`DESIGN.md`（兼容 Stitch 规范）与可选 `components.manifest.json`（Auto Layout + Variants + 语义令牌绑定）命名同构。正向转出生成原生可编辑变量与组件；人类画布修订后仅差量回流可互转层并过机检复验，保留平台专有规则与权利规章只读。

接手时读项目 `HANDOFF.md`，用当前能力重验相关反例；纠错后只将实测有效的改法与失效条件写回项目，定期清理过期的模型补丁警告。只读任务不落盘。`brand.json` 是可选索引，`docs/00–06`、模板与示例仅供查阅；结构不合用就换表达，保持原件完整。

### 分工、媒介顺序与规模弹性

1. **分工边界**
   - 智能体承担重活：实算 WCAG 2.2 对比度，核对印刷尺寸、静音区、令牌、契约一致性与四元许可，并保留证据。交付前打开最终文件，双向追查易丢细节与高风险主张，未验项如实标注。
   - 用户只做高杠杆判断：最多提五问，可以零问；已知信息直接沿用，锚点去留与方案选拔在真实作品上判断。
2. **媒介验证顺序（静态优先 → Web/AI 契约 → 动态可选）**
   - **Tier 1（静态基石）**：规范先在 16:9 静态演示文稿（`deck-specimen.html`）与模拟出版物（`publication-specimen.html`，CSS `@page` A4 / 3mm 出血 / K100 纯黑）中成立，脱离悬停、动效与背光。
   - **Tier 2（Web 活体手册与三端契约）**：在 Tier 1 基础上交付离线自包含的 `brand-book.html`（Light / Dark / `forced-colors`）、`DESIGN.md`、`tokens.css`、`tokens.dtcg.json`、`docs-theme-starter.css` 及可选 `components.manifest.json`。
   - **Tier 3（动态层 · 默认关闭）**：仅在显式传入 `--with-motion` 时生成 `motion-specimen.html` 与 `motion.tokens.css`，并配对 `prefers-reduced-motion: reduce` 静态终帧。
3. **组织规模弹性（`meta.org_scale`）**
   - `solo`（默认）：单人签字（`steward` 或 `signed_by` 任一非空），规则 `<= 15`、不变量 `<= 4`，盲区库过滤为 12 道核心设计题。
   - `club`（3–10 人）：单人或小组签字，规则 `<= 25`、不变量 `<= 6`。
   - `community`（开源社区）：Steward 评审或双签，规则 `<= 40`、不变量 `<= 8`。
   - `org`（实体机构）：规则 `<= 40`、不变量 `<= 8`，仅 `lifecycle_state == "active"` 时强制 `designer` + `brand_owner` 双签。
4. **候选状态（`meta.lifecycle_state`）**
   - 阶段为 `seed` → `candidate`（默认） → `pilot` → `active` → `archived`。`candidate` 同样产出完整静态与 Web 作品，并在页角标注 `CANDIDATE PROPOSAL · 待选拔候选方案（未正式投用）`；多方案选拔并排展示同一任务下的真实作品。
5. **可观测性与旧稿隔离**
   - 使用 `python tools/spine.py` 时可用 `--state <path>` 按项目隔离状态文件；`--format tui` 为默认终端视图，`--format json` 输出 `< 2 KB` 紧凑遥测。
   - 处理早期旧稿先运行 `spine.py strip` 或手工隔离只读原件，分记裸视觉锚点与解释散文；隔离散文保持独立，不混入 `L0`/`L1`。

## 2. Codex 独立执行与语言准则

Codex 在本地独立运行（默认独立 Git Worktree）时遵循以下约定：

1. **按风险直接推进**
   - 低风险、可逆的实现细节自行采用合理假设并直接修改文件，把假设写进摘要；仅在不可逆变更或高杠杆架构分歧时停下确认。
   - 核心改动完成且对应校验通过后再报告完成。
2. **保护既有测试**
   - 保持既有测试断言完整，保留真实实现，不添加 `.skip` / `xit` / `@pytest.mark.skip`，改动收束在任务范围内。
3. **直述文风，去 AI 腔**
   - 源码、测试、HTML 标本、配置注释与变更说明直接陈述事实与机检结果，不写免责声明、辩解或 `As an AI` 等防御套话。
   - 少用固定总结标签（`Bottom Line:`、`In short:`、`Conclusion:`）、无端否定对举（`不是 X，而是 Y`）与空洞修饰；几句话能讲清的说明直接用自然段落，不强拆多层列表。
4. **按改动半径自验**
   - 结束前按改动范围运行最小必要校验（改文档或令牌跑 `validate.py` / `spine.py contract`，改脚本跑对应单元测试），确认退出码为 `0` 并核对 `git diff`；测试通过且无新报错时直接收口，不因焦虑反复扩大测试面。

## 3. 开发与工程红线

- **干净升级**：正式投用前统一升级至 `"$spec": "brand-spine/3.0"`，不保留 `2.0/2.1` 兼容分支。
- **零外部依赖**：`tools/*.py` 仅用 Python 3.8+ 标准库；所有 `.html` 标本与手册离线自包含，无外部 CDN 请求。
- **边界防污染**：UI 组件词（按钮、悬停、断点、内边距、z-index 等）与状态色留在序位 3（`web_interaction` / `DESIGN.md` / `components.manifest.json`），不混入 Brand Core（`L2` / `assets`）；受限主标按四元许可切割管理，不套用 `CC BY` / `CC0`。
- **受保护脚手架**：修改 `.codex/*`、`tools/codex-sprint.sh`、`tools/codex-pretool-guard.sh`、`tools/codex-stop-gate.sh` 与 `tools/receipt.schema.json` 前须获人类明确授权。
- **只发布框架**：项目原件、示例、交接与产物留在本机，确保公开文档和测试在无本地材料的全新克隆中独立通过。

## 4. 按需查阅与模型路由

- 延伸说明：[本地工具的适用范围](tools/README.md) · [跨任务验收](docs/07-rehearsal.md)
- 模型档位：调用 `./tools/codex-sprint.sh` 时仅传抽象档位 `sol`、`astra` 或 `fork-astra`，由内置 `resolve_latest_tier` 动态解析，不在脚本或契约文本中硬编码具体模型版本号。
