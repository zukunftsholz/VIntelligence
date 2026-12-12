# VIntelligence · Brand Spine

给开源社团、独立作者和公益组织做品牌规范的本地工作方法（定位为 Frontify 规范门户与设计令牌层的轻量开源替代；海量图库外接对象存储/DAM，非技术自助套版交由 Figma/Canva 或智能体现场出稿）。**把项目原件和用途交给智能体，拿回能直接用的作品，以及下一位创作者、Agent 与 Figma/Stitch 都能准确复用的规范。** 遵循自然设计四序位：**设计本身 → 附着内涵（可选） → Web 交互栈 → 权利规章（发布闸门）**。

## 现在就用

入口只有一份：[skills/brand-spine/SKILL.md](skills/brand-spine/SKILL.md)。能读 Markdown 的 Harness 就能用。支持技能发现的环境直接加载 `skills/brand-spine/`；其他环境把这份文件作为任务上下文。不需要安装、API 密钥、MCP、指定模型或常驻进程。

> 读 `skills/brand-spine/SKILL.md`。用 `项目目录` 里的原件，为 `谁、在哪使用` 制作一套候选规范，写到 `新的输出目录`。检查最容易丢失的细节，打开实物验收。

也可以只说「修一下这页纸上看不清的图例」或「审查这次迁移漏了什么，不改文件」。任务范围由人定，构图、工具、调查深度与试验由智能体定。已有项目先读项目内的 `HANDOFF.md`，不用重做问卷。

## 项目材料放在哪里

仓库只发布框架，不附带项目原件或成品。项目可以放在仓库外，也可以在本地新建 `projects/`，按项目分开存放原件、决定、交接记录和候选作品。不要把整个项目目录当成交付目录。

`projects/`、`examples/`、`out/` 和 `.spine/` 默认不纳入 Git。提交框架改动前检查暂存内容，尤其是截图、嵌入图片、校订合稿和指向本机的链接。

## 什么会留下来

完整委托先做静态演示和模拟出版，再交付离线手册、`DESIGN.md`、`tokens.dtcg.json`、`tokens.css`、文档主题及可选的 `components.manifest.json`；动效按需提供。在 Web 交互层可按需协同 **Chrome Modern Web Guidance (MWG)** 与 **`taste-skill`**，确保意图、感官、体验与诚挚（反 AI Slop）四重不偏离，并支持 **Figma / Stitch MCP** 准确读取与双向无损互转。

候选方案同样交付完整作品，不自动投用；权利与许可规章在 `pilot`/`active` 投用前作为发布闸门冻结。每次纠错都用同一个失败场景重试。智能体在项目内维护简短交接，只记实测有效的改法和失效条件，下一轮先复验；[用不同委托检验这套方法](docs/07-rehearsal.md)。

## 需要时再查

| 遇到的问题 | 参考材料 |
|---|---|
| 旧稿里视觉信息和解释混在一起 | [重锚定](skills/brand-anchor/SKILL.md) · [提炼](skills/brand-distill/SKILL.md) · [余料去向](skills/brand-triage/SKILL.md) |
| 如何从实物提炼设计规范 | [工作架构](docs/01-architecture.md) · [造型参考](docs/00-design-foundations.md) · [实际案例](docs/02-cases.md) |
| 实体、授权、印刷、产品的边界 | [组织架构](docs/04-total-architecture.md) · [媒介边界](docs/06-standards-and-media-boundary.md) · [研究底稿](research/) |
| 三重友好标准模板 | [DESIGN.md](templates/DESIGN.md) · [tokens.dtcg.json](templates/tokens.dtcg.json) · [components.manifest.json](templates/components.manifest.json) |
| 最小可运行契约示例 | [examples/minimal](examples/minimal/)（已通过 `contract --strict`） |
| 核算、契约校验、查档或维护台账 | [可选本地工具](tools/README.md)（Windows 运行 hook 需在 `PATH` 中提供 Git Bash） |

参考中的色值、字体、页数、构图和示例政策都不是项目默认值。工具只能回答「比值是多少」，不能回答「这一页是否还像这个项目」。代码与模板采用 [MIT](LICENSE) 许可，文档与研究采用 [CC BY 4.0](LICENSE-DOCS) 许可。
