# 本地工具是可选的

常规制作只需 [工作说明](../skills/brand-spine/SKILL.md) 和项目材料。以下工具不写设计、不作授权决定；用 Python 3.8+ 标准库即可运行，`snapshot` 另需本机 Chromium 系浏览器。所有命令从仓库根目录运行，输出到新路径。

将 `projects/work/` 换成自己的本地路径。`draft.md` 是旧稿，`brand.json` 是可选索引，`edition/` 只放已审阅的交付文件。按手头已有的材料选用命令，不必逐条执行。

```sh
python -B tools/spine.py
python -B tools/spine.py strip projects/work/draft.md -o .spine/work/strip
python -B tools/spine.py reanchor --anchors .spine/work/strip/visual-anchors.json -o .spine/work/questions.md
python -B tools/validate.py projects/work/brand.json
python -B tools/spine.py snapshot projects/work/edition -o .spine/work/screens
python -B tools/spine.py build projects/work/edition -o .spine/work/copy
python -B tools/spine.py inspect --format json
python -B -m unittest discover -s tests -p test_framework.py
```

- `strip` 仅处理 UTF-8 文本并保留隔离副本；面对 PDF、图片或原生文件时先留存原件，只把文本导出交给它。`reanchor` 生成供智能体筛选的未勾选草稿，不要直接把整张提取结果抛给人。原 `anchor` 命令已撤下，现由智能体根据人类确认记录整理，不凭复选框顺序生成理念。
- `assets scan <目录> [--brand <索引>] -o <清单.json>` 统计本地图片与字体；文件名推断不能决定用途，许可字段只反映索引声明。原 `assets derive`、`render` 与锁版批处理已撤下。单色、缩印与头像版本须核对原件与使用条件，不可把所有填色统一替换为 `currentColor`。
- [可选空索引](../templates/brand.json) 的 `$spec` 为 `brand-spine/3.0`，不读取其他版本。仅在委托要求结构化索引时运行 `validate.py`。`intent` 与 `principles` 可空或省略；规则用 `source` 定位原件、样张或实测，或用 `why` 引用原则；原则用 `source` 定位人类决定，或用 `because` 引用取舍。空索引、无依据规则与断开引用仍报错；`--strict` 将警告计作失败。`triage.py` 仅用于已有结构化台账；签字须由项目授权人确认。
- `snapshot` 仅截 HTML 首屏，浏览器失败直接报错，不再合成预览图；仅对已审阅的本地作品运行。`compare <A.html> <B.html> -o <对照.html>` 并排嵌入两份自包含作品并禁用脚本，交互项须分别打开实物测试。
- **`build` 的输入改为已审阅的交付目录**（直接调用 `build_kit.py` 同理）：仅检查七个必备文件非空并原样复制全部附件到不存在的新目录，遇隐藏文件、链接、交接或隔离件即报错。执行前核对目录内每个文件均适合交付，勿传项目根目录。存在动效文件时须显式传 `--with-motion` 且成对出现；命令不合成缺失文件，也不校验内容、印前、授权或审美。
- `spine.py` 无参数运行显示工作说明；其余命令默认 TUI，`--format json` 输出紧凑结果。`.spine/state.json` 仅为最近一次本地操作记录，不是项目记忆。`mcp` 为可选项，stdio 客户端先读 `spine_guide`（同一份 Markdown），不再提供模板工具；可用 `mcp --self-test` 检查接线。
