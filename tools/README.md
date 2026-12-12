# 本地工具是可选的

常规制作只需 [工作说明](../skills/brand-spine/SKILL.md) 和项目材料。以下工具不写设计、不作授权决定；用 Python 3.8+ 标准库即可运行，`snapshot` 另需本机 Chromium 系浏览器（Windows / macOS / Linux 自动探测，也可用 `SPINE_BROWSER` 指定路径）。所有命令从仓库根目录运行，输出到新路径。

将 `projects/work/` 换成自己的本地路径。`draft.md` 是旧稿，`brand.json` 是可选索引，`edition/` 只放已审阅的交付文件。按手头已有的材料选用命令，不必逐条执行。

```sh
python -B tools/spine.py guide   # 同无参数运行，打印入口说明
python -B tools/spine.py strip projects/work/draft.md -o .spine/work/strip
python -B tools/spine.py reanchor --anchors .spine/work/strip/visual-anchors.json -o .spine/work/questions.md
python -B tools/validate.py projects/work/brand.json [--strict] [--release-check] [--format json]
python -B tools/spine.py contract projects/work/edition [--strict]
python -B tools/spine.py diff-tokens base/tokens.dtcg.json incoming/tokens.dtcg.json [--brand projects/work/brand.json]
python -B tools/spine.py snapshot projects/work/edition --viewport 1280x720 [--color-scheme dark] [--reduced-motion] [--print-pdf] -o .spine/work/screens
python -B tools/spine.py build projects/work/edition -o .spine/work/copy
python -B tools/spine.py inspect --format json
python -B -m unittest discover -s tests -v
```

- `strip` 仅处理 UTF-8 文本并保留隔离副本（支持中文色值与中文字体名及印刷/Web 常见单位）；面对 PDF、图片或原生文件时先留存原件，只把文本导出交给它。`reanchor` 生成供智能体筛选的未勾选草稿，不要直接把整张提取结果抛给人。
- `assets scan <目录> [--brand <索引>] -o <清单.json>` 统计本地图片（含 `.svg/.png/.jpg/.webp/.ico/.avif/.pdf`）与字体（`.woff2/.woff/.ttf/.otf`）；文件名推断不能决定用途，许可字段只反映索引声明。
- [可选空索引](../templates/brand.json) 的 `$spec` 为 `brand-spine/3.0`，按**四序位（设计本身 → 附着内涵 → Web 交互栈 → 权利规章）**组织。`validate.py` 按 `lifecycle_state` 分阶段设闸：`seed`/`candidate` 阶段仅硬拦设计本身问题，不催填权利规章；`pilot`/`active` 或显式传 `--release-check` 时启动四元许可、实体与签字发布门禁。
- `contract`（或 `validate.py --contract <交付目录>`）校验**三重友好与 Figma/Stitch MCP 双向互转契约**：核对 `tokens.dtcg.json` 的 `$type`/`{alias}`/明暗模式对称、`DESIGN.md` 的令牌引用、`tokens.css` 同步覆盖率以及可选 `components.manifest.json` 的 Auto Layout 与语义令牌绑定。
- `snapshot` 仅截 HTML 首屏，支持 `--viewport WxH`（如 `1280x720` 或 `390x844` 窄屏），浏览器失败直接报错，不再合成预览图。`compare <A.html> <B.html> -o <对照.html>` 并排嵌入两份自包含作品并禁用脚本。
- **`build` 的输入为已审阅的交付目录**（直接调用 `build_kit.py` 同理）：仅检查七个必备文件非空并原样复制全部附件到不存在的新目录，遇隐藏文件、链接、交接或隔离件即报错。存在动效文件时须显式传 `--with-motion` 且成对出现。
- `spine.py` 支持 `--state <path>` 按项目隔离状态遥测（默认 `.spine/state.json`）；无参数运行显示工作说明；`--format json` 输出紧凑结果。`mcp` 为可选项，提供 8 个 stdio 工具（含进程内结构化 `spine_validate`、`spine_check_contract` 与 `spine_diff_tokens`），可用 `mcp --self-test` 检查接线。
- **Windows 环境说明**：`.codex/hooks.json` 与 `tests/test_hooks.py` 通过 `bash` 调用 `tools/codex-*.sh`。在 Windows 上运行前需安装 Git for Windows 并确保 Git Bash（如 `C:\Program Files\Git\bin`）位于 `PATH` 中且优先于未配置发行版的 `System32\bash.exe`。
