#!/usr/bin/env python3
"""Optional Brand Spine index & contract validator. Zero dependencies (Python 3.8+).
Usage:
  python validate.py brand.json [--strict] [--release-check] [--format json|text]
  python validate.py --contract <edition_dir> [--strict] [--format json|text]
Exit code 0 = pass, 1 = errors (warnings don't fail unless --strict)."""
import json
import re
import sys
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

SPEC = "brand-spine/3.0"
TIERS = {"invariant", "strong", "flexible"}
DOMAINS = ["NAM", "LOGO", "COL", "TYP", "IMG", "ICO", "MOT", "SND", "VOI", "CMP"]
VAGUE_ZH = [
    "现代", "简洁", "直观", "专业", "年轻", "有活力", "高端", "科技感", "友好",
    "极致", "大气", "高级", "时尚", "大方", "优雅", "清新",
]
VAGUE_EN = [
    "modern", "clean", "intuitive", "professional", "sleek", "premium",
    "vibrant", "friendly", "innovative",
]
VAGUE = VAGUE_ZH + VAGUE_EN
VAGUE_SAFE_ZH = ("现代主义", "后现代", "专业术语", "高级设置", "直观对比")

UI_WORDS_ZH = ["按钮", "悬停", "断点", "内边距", "组件", "表单", "输入框", "状态色", "栅格", "弹窗", "导航栏", "px 圆角"]
UI_WORDS_EN = ["hover", "breakpoint", "padding", "margin", "component", "grid column", "z-index", "tooltip", "modal", "focus ring", "aria-", "ms ease", "easing"]
UI_WORDS = UI_WORDS_ZH + UI_WORDS_EN

RELATIONS = {"master", "endorsed", "affiliated", "badged", "community-open", "independent", "cobrand"}
INHERITS = {"full", "core", "intent", "none"}
SPDX_FONT_OK = re.compile(r"^(OFL-1\.1(-RFN|-no-RFN)?|Apache-2\.0|MIT|CC0-1\.0|GPL-.*|BSD-.*|LicenseRef-[A-Za-z0-9.\-]+)$")
# CJK-safe 6-digit hex pattern (avoids \b failing when adjacent to CJK characters).
HEX_RE = re.compile(r"(?<![0-9A-Fa-f])#[0-9A-Fa-f]{6}(?![0-9A-Fa-f])")
RULE_BUDGETS = {"solo": (15, 4), "club": (25, 6), "community": (40, 8), "org": (40, 8)}
LIFECYCLE_STATES = ("seed", "candidate", "pilot", "active", "archived")
MAX_RULE_CHARS = 60

DTCG_TYPES = {
    "color", "dimension", "fontFamily", "fontWeight", "duration", "cubicBezier",
    "number", "strokeStyle", "border", "transition", "shadow", "gradient", "typography",
}
ALIAS_RE = re.compile(r"^\{([A-Za-z0-9_.\-]+)\}$")
CSS_VAR_RE = re.compile(r"--([A-Za-z0-9_-]+)\s*:")

# Backward-compatible module-level buffers populated by main().
errs, warns = [], []


def rel_lum(hex_str):
    h = hex_str.lstrip("#")
    rgb = [int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast_ratio(c1, c2):
    l1, l2 = rel_lum(c1), rel_lum(c2)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def contrast_matrix(d):
    for pair in d.get("assets", {}).get("contrast_pairs", []):
        fg, bg = pair.get("fg", ""), pair.get("bg", "")
        if not all(isinstance(c, str) and re.fullmatch(r"#[0-9A-Fa-f]{6}", c) for c in (fg, bg)):
            continue
        ratio = contrast_ratio(fg, bg)
        if ratio < float(pair.get("min_ratio", 4.5)):
            grade = "FAIL"
        else:
            grade = "PASS AAA" if ratio >= 7 else "PASS AA" if ratio >= 4.5 else "PASS LARGE"
        yield fg, bg, ratio, grade


def _match_vague(text):
    scrubbed = text
    for safe in VAGUE_SAFE_ZH:
        scrubbed = scrubbed.replace(safe, "")
    hits = []
    for w in VAGUE_ZH:
        if w in scrubbed:
            hits.append(w)
    low = scrubbed.lower()
    for w in VAGUE_EN:
        if re.search(rf"\b{re.escape(w)}\b", low):
            hits.append(w)
    return hits


def _match_ui_words(text):
    hits = []
    low = text.lower()
    for w in UI_WORDS_ZH:
        if w in low:
            hits.append(w)
    for w in UI_WORDS_EN:
        pat = rf"(?<![a-z0-9_-]){re.escape(w)}(?![a-z0-9_-])" if not w.endswith("-") else re.escape(w)
        if re.search(pat, low):
            hits.append(w)
    return hits


def _check_basis(item, key, targets, add_err):
    ident = item.get("id", "?")
    source = item.get("source", "")
    refs = item.get(key, [])
    if not isinstance(refs, list) or not all(isinstance(r, str) and r.strip() for r in refs):
        add_err(f"{ident}: {key} 须为 ID 列表")
        return []
    if not refs and not (isinstance(source, str) and source.strip()):
        add_err(f"{ident}: 缺依据，提供 source 定位或 {key} 引用")
    for ref in refs:
        if ref not in targets:
            add_err(f"{ident}: {key} 指向不存在的 ID {ref}")
    return refs


def validate_brand(d, strict=False, release_check=False):
    """Stateless validator following the 4-stage sequence:
    Stage 1 (Design & Form) -> Stage 2 (Attached Intent) -> Stage 3 (Web Stack) -> Stage 4 (Rights & Governance).
    During seed/candidate (without release_check), Stage 4 governance gaps do not fail validation."""
    local_errs = []
    local_warns = []
    E = local_errs.append
    W = local_warns.append

    if not isinstance(d, dict):
        E("根对象须为 JSON object")
        return {"ok": False, "errors": local_errs, "warnings": local_warns, "summary": {}, "contrast_matrix": []}

    if d.get("$spec") != SPEC:
        E("$spec 必须为 " + SPEC)
    meta = d.get("meta", {})
    scale = meta.get("org_scale", "solo")
    lifecycle_state = meta.get("lifecycle_state", "candidate")
    if scale not in RULE_BUDGETS:
        E(f"meta.org_scale 非法（{scale}）")
        scale = "solo"
    if lifecycle_state not in LIFECYCLE_STATES:
        E(f"meta.lifecycle_state 非法（{lifecycle_state}）")
        lifecycle_state = "candidate"
    max_rules, max_invariant = RULE_BUDGETS[scale]
    enforce_governance = release_check or lifecycle_state in ("pilot", "active")

    # ---- Stage 2 (Optional Attached Intent & Principles) ----
    intent = d.get("intent", {}) or {}
    if intent.get("purpose") and len(intent["purpose"]) > 60:
        W("intent.purpose 过长（建议 ≤ 40 字）")

    beliefs = {b.get("id"): b for b in intent.get("beliefs", [])}
    for i, b in beliefs.items():
        if not i:
            E("信念缺 id")
        if not b.get("statement"):
            E(f"{i}: statement 为空")
        if not b.get("over") or not re.search(r"(而非|宁可|胜过|over|rather than)", b["over"]):
            E(f"{i}: 缺取舍句（over 须含「而非/宁可/胜过/over/rather than」）")
        if b.get("status") == "inferred":
            W(f"{i}: 信念为 inferred，需人确认")
    for p in intent.get("personality", []):
        if not (isinstance(p.get("position"), int) and 1 <= p["position"] <= 5):
            E(f"personality {p.get('axis')} position 须为 1–5")
    if intent.get("differentiator") and not intent["differentiator"].get("test"):
        W("differentiator.test 缺失：异于同类的一条可测试差异")

    principles = {p.get("id"): p for p in d.get("principles", [])}
    used_beliefs = set()
    for i, p in principles.items():
        if not i:
            E("原则缺 id")
        for k in ("statement", "so_that", "not_that"):
            if not p.get(k):
                E(f"{i}: 缺 {k}")
        used_beliefs.update(_check_basis(p, "because", beliefs, E))
    for b in beliefs:
        if b not in used_beliefs:
            W(f"信念 {b} 未被任何原则引用（孤儿信念）")

    # ---- Stage 1 (Design & Form: Identity, Assets, Foundations, Media Profiles) ----
    rules, seen = {}, set()
    used_principles = set()
    for dom, lst in d.get("identity", {}).items():
        if dom not in DOMAINS:
            E(f"未知要素域 {dom}")
            continue
        for r in lst:
            rid = r.get("id", "?")
            if rid in seen:
                E(f"规则 ID 重复 {rid}")
            seen.add(rid)
            rules[rid] = r
            if not rid.startswith(dom + "-"):
                E(f"{rid}: ID 前缀应为 {dom}-")
            if r.get("tier") not in TIERS:
                E(f"{rid}: tier 非法")
            if not r.get("rule"):
                E(f"{rid}: rule 为空")
                continue
            if not r.get("test"):
                E(f"{rid}: 缺 test")
            if len(r["rule"]) > MAX_RULE_CHARS:
                W(f"{rid}: rule 超过 {MAX_RULE_CHARS} 字")
            used_principles.update(_check_basis(r, "why", principles, E))
            for v in _match_vague(r["rule"]):
                E(f"{rid}: rule 含模糊词「{v}」（量化进 test 或删除）")
            if dom != "LOGO":
                for u in _match_ui_words(r["rule"]):
                    E(f"{rid}: rule 含 UI 词「{u}」（须剥离至序位 3 Web 交互层）")
                for u in _match_ui_words(r.get("test", "")):
                    W(f"{rid}: test 含 UI 词「{u}」")
            if re.search(r"(应当|尽量|力求|务必|切记)", r["rule"]):
                W(f"{rid}: 请用祈使句，避免「应当/尽量/务必」")
    for p in principles:
        if p not in used_principles:
            W(f"原则 {p} 未被任何规则引用")

    n_inv = sum(1 for r in rules.values() if r.get("tier") == "invariant")
    if len(rules) > max_rules:
        E(f"规则总数 {len(rules)} > {max_rules}")
    if n_inv > max_invariant:
        E(f"invariant {n_inv} > {max_invariant}")
    if n_inv == 0:
        E("至少需要 1 条 invariant（识别性最小集合）")
    for must in ("LOGO", "COL", "TYP", "VOI"):
        if not d.get("identity", {}).get(must):
            E(f"要素域 {must} 为空（必答域）")

    mots = d.get("identity", {}).get("MOT", [])
    if mots:
        mot_text = " ".join((m.get("rule", "") + " " + m.get("test", "")) for m in mots).lower()
        if not re.search(r"(静态|静止|减弱动效|reduced-motion|static|关闭动效)", mot_text):
            E("MOT 定义了动效规则但缺静态/减弱动效替代（WCAG 2.2 SC 2.3.3 门禁）")

    for x in d.get("expression", []):
        for u in x.get("uses", []):
            if u not in rules:
                E(f"expression {x.get('id')}: 引用不存在的规则 {u}")

    assets = d.get("assets", {})
    declared_hex = set()
    for c in assets.get("colors", []):
        for hk in ("hex", "dark_hex"):
            hv = c.get(hk)
            if hv:
                if not re.fullmatch(r"#[0-9A-Fa-f]{6}", hv):
                    E(f"颜色 {c.get('name')}.{hk}: hex 非法（{hv}）")
                else:
                    declared_hex.add(hv.lower())
        pr = c.get("print_ref")
        if isinstance(pr, dict) and pr.get("cmyk") and not pr.get("icc_profile"):
            E(f"颜色 {c.get('name')}: 禁止裸 CMYK（{pr['cmyk']}），须绑定 icc_profile（如 FOGRA51/CGATS21_CRPC6）")
        if isinstance(pr, dict) and re.search(r"pantone", json.dumps(pr, ensure_ascii=False), re.I) and not pr.get("lab"):
            W(f"颜色 {c.get('name')}: 依赖 Pantone 且缺设备无关 Lab 锚点（注意 Adobe 2022 后 Pantone 付费墙）")

    pairs = assets.get("contrast_pairs", [])
    if not pairs:
        W("assets.contrast_pairs 缺失（建议至少验证主色在浅/深底的 WCAG 2.2 对比度）")
    for idx, cp in enumerate(pairs, 1):
        fg, bg, mn = cp.get("fg", ""), cp.get("bg", ""), cp.get("min_ratio", 4.5)
        if not (re.fullmatch(r"#[0-9A-Fa-f]{6}", fg) and re.fullmatch(r"#[0-9A-Fa-f]{6}", bg)):
            E(f"contrast_pairs[{idx}]: fg/bg 非法 hex")
            continue
        ratio = contrast_ratio(fg, bg)
        if ratio < float(mn):
            E(f"contrast_pairs[{idx}] ({cp.get('context', '')}): {fg} on {bg} 实算对比度 {ratio:.3f}:1 < 要求 {mn}:1（可行性门禁失败，请修改 L2 色板）")

    for t in assets.get("typefaces", []):
        lic = t.get("license", "")
        if not lic and enforce_governance:
            W(f"字体 {t.get('name')}: 缺许可证")
        elif lic and not SPDX_FONT_OK.match(lic):
            W(f"字体 {t.get('name')}: 许可「{lic}」非标准 SPDX ID（如 OFL-1.1 / OFL-1.1-RFN / OFL-1.1-no-RFN / Apache-2.0）")
        if t.get("embeddable") is False:
            E(f"字体 {t.get('name')}: 禁止嵌入 PDF/EPUB（违反出版准入闸门）")

    for lg in assets.get("logos", []):
        lg_id = lg.get("id") or lg.get("name") or lg.get("file") or "?"
        if lg.get("status") == "pending_asset":
            if enforce_governance:
                E(f"标识 {lg_id}: 仍处于 pending_asset 待补齐状态（发布前须替换为实产资产）")
            else:
                W(f"标识 {lg_id}: 处于 pending_asset 待补齐状态（已保留槽位与提示词规格）")
        origin = str(lg.get("origin", "")).lower()
        ext = Path(str(lg.get("file", ""))).suffix.lower()
        is_dit_or_raster = origin in ("dit", "ai_raster", "ai-raster", "text_to_image") or (
            lg.get("ai_generated") is True and ext != ".svg"
        )
        is_ai_svg = (ext == ".svg" and lg.get("ai_generated") is True) or origin in (
            "ai_svg", "ai-svg", "ai_vector", "ai-vector"
        )
        human_confirmed = bool(lg.get("human_reviewed") is True or lg.get("reviewed_by"))
        if is_dit_or_raster:
            if enforce_governance:
                E(f"标识 {lg_id}: DiT 等文生图位图产物（{lg.get('file') or '未命名'}）不得充当正式商标")
            else:
                W(f"标识 {lg_id}: DiT/文生图探索草图（仅限 seed/candidate 阶段，不可直接作正式商标）")
        elif is_ai_svg and not human_confirmed:
            if enforce_governance:
                E(f"标识 {lg_id}: 未经人类目测确认的 AI 生成矢量图不得充当正式商标（须标注 human_reviewed: true 或 reviewed_by）")
            else:
                W(f"标识 {lg_id}: AI 生成矢量图尚待人类目测确认（确认后可标注 human_reviewed: true）")

    pending_assets = (d.get("provenance") or {}).get("pending_assets") or []
    if pending_assets:
        if enforce_governance:
            E(f"provenance.pending_assets 仍有 {len(pending_assets)} 项未补齐资产（发布前须闭环）")
        else:
            W(f"provenance.pending_assets 含 {len(pending_assets)} 项待补齐资产槽位（无生图接口降级产物）")

    for mp in d.get("media_profiles", []):
        mpid = mp.get("id", "?")
        for rid in mp.get("compiles_from", []):
            if rid not in rules:
                E(f"media_profiles {mpid}: 引用不存在的规则 {rid}")
        blob = json.dumps(mp, ensure_ascii=False)
        for hx in HEX_RE.findall(blob):
            if declared_hex and hx.lower() not in declared_hex:
                E(f"media_profiles {mpid}: 含未在 assets.colors 声明的色值 {hx}（媒介档案不得新增品牌色）")

    fnd = d.get("foundations", {})
    if fnd:
        froles = fnd.get("color", {}).get("roles", {})
        for rname, rhx in froles.items():
            if rhx:
                if not re.fullmatch(r"#[0-9A-Fa-f]{6}", rhx):
                    E(f"foundations.color.roles.{rname}: 非法 hex（{rhx}）")
                elif declared_hex and rhx.lower() not in declared_hex:
                    E(f"foundations.color.roles.{rname}: 色值 {rhx} 未在 assets.colors 声明")
        fscale = fnd.get("typography", {}).get("scale", {})
        order = ["hero", "h1", "h2", "lead", "body", "caption"]
        prev_px, prev_k = None, None
        for ok_k in order:
            if ok_k in fscale and isinstance(fscale[ok_k].get("px"), (int, float)):
                cur = fscale[ok_k]["px"]
                if prev_px is not None and cur > prev_px:
                    E(f"foundations.typography.scale: {ok_k}({cur}px) 大于上一级 {prev_k}({prev_px}px)，字阶须单调递减")
                prev_px, prev_k = cur, ok_k
        pg = fnd.get("grid_and_space", {}).get("print_grid", {})
        if pg:
            if isinstance(pg.get("bleed_mm"), (int, float)) and pg["bleed_mm"] < 2:
                E(f"foundations.grid_and_space.print_grid.bleed_mm ({pg['bleed_mm']}) < 2mm（低于印前出血底线）")
            for side in ("top", "bottom", "inside", "outside"):
                mv = pg.get("margins_mm", {}).get(side)
                if isinstance(mv, (int, float)) and mv <= 0:
                    E(f"foundations.grid_and_space.print_grid.margins_mm.{side} 必须 > 0")

    # ---- Stage 3 (Optional Web Interaction Stack) ----
    web = d.get("web_interaction", {}) or {}
    if web:
        baseline = web.get("platform_baseline", "")
        if baseline and baseline not in ("widely-available", "newly-available", "progressive"):
            W(f"web_interaction.platform_baseline 建议为 widely-available / newly-available / progressive（当前：{baseline}）")
        if web.get("motion_profile") and not web.get("reduced_motion_fallback"):
            E("web_interaction 声明了 motion_profile 但缺 reduced_motion_fallback（须提供静态终帧）")

    # ---- Stage 4 (Rights & Governance: Staged Release Gate) ----
    arch = d.get("architecture", {}) or {}
    ents = arch.get("entities", [])
    if not ents and scale != "solo" and enforce_governance:
        E("architecture.entities 缺失（至少声明主品牌）")
    masters = [e for e in ents if e.get("relation") == "master"]
    if ents and len(masters) != 1:
        E(f"必须恰有 1 个 master，当前 {len(masters)}")
    eids = set()
    for e in ents:
        eid = e.get("id", "?")
        if eid in eids:
            E(f"实体 ID 重复 {eid}")
        eids.add(eid)
        rel, inh = e.get("relation"), e.get("inherits")
        if rel not in RELATIONS:
            E(f"{eid}: relation 非法（{rel}）")
            continue
        if inh not in INHERITS:
            E(f"{eid}: inherits 非法（{inh}）")
            continue
        for k in ("type", "naming", "approval"):
            if not e.get(k):
                E(f"{eid}: 缺 {k}")
        if rel == "master" and inh != "full":
            E(f"{eid}: master 必须 inherits=full")
        if rel == "endorsed" and inh not in ("full", "core", "none"):
            E(f"{eid}: endorsed 仅允许 full/core（视觉计划）或 none（伞状 House-of-Brands）")
        if rel == "affiliated":
            if inh != "core":
                E(f"{eid}: affiliated（官方分会）必须 inherits=core")
            if str(e.get("approval", "")).lower() in ("none", "无需批准", "no"):
                E(f"{eid}: affiliated 不得免审批（防商标法裸许可，须签书面协议并留撤销权）")
        if rel == "badged" and inh != "none":
            E(f"{eid}: badged（认证/生态徽章）必须 inherits=none")
        if rel == "community-open" and not (e.get("open_asset") or e.get("marker")):
            E(f"{eid}: community-open 须声明独立社区开放标（open_asset）或划界规则（marker）")
        if rel == "independent" and inh not in ("intent", "none"):
            E(f"{eid}: independent 仅允许 intent/none")
        if rel == "cobrand" and not e.get("lockup"):
            E(f"{eid}: cobrand 须声明 lockup 并置规则")
        for mk in ([e["marker"]] if e.get("marker") else []) + e.get("lockup_rules", []):
            if mk not in rules:
                E(f"{eid}: 引用不存在的规则 {mk}")

    stages = arch.get("lifecycle", [])
    if not stages and scale != "solo" and enforce_governance:
        W("architecture.lifecycle 缺失（须显式声明阶段与托管/视觉关系）")
    for s in stages:
        if s.get("relation") not in RELATIONS | {"none"}:
            E(f"lifecycle {s.get('stage')}: relation 非法")
        if s.get("inherits") not in INHERITS | {"-"}:
            E(f"lifecycle {s.get('stage')}: inherits 非法")
    flows = arch.get("processes", {})
    if scale != "solo" and enforce_governance:
        for k in ("exception", "audit", "rfc", "onboarding"):
            if not flows.get(k):
                W(f"architecture.processes.{k} 缺失")

    g = d.get("governance", {}) or {}
    al = g.get("assets_license")
    if not al:
        if enforce_governance:
            W("governance.assets_license 缺失")
    elif isinstance(al, str):
        if re.search(r"(标识|logo|商标)[^;；。\n]{0,20}(cc[\s\-]?by|cc0)", al, re.I):
            E("governance.assets_license: 受限主标识严禁套用 CC BY / CC0（改用可撤销商标政策或 Debian 双标分轨）")
    elif isinstance(al, dict):
        marks = al.get("marks", "")
        if not marks:
            if enforce_governance:
                E("governance.assets_license.marks 缺失")
        elif re.search(r"(cc[\s\-]?by|cc0)", marks, re.I) and not re.search(r"(禁用|不适用|排除|双标|open[\s\-]?use|仅开放标)", marks, re.I):
            E("governance.assets_license.marks: 受限主标识严禁套用 CC BY / CC0（改用可撤销商标政策或双标分轨）")
        if enforce_governance:
            for slot in ("content", "fonts", "code_tokens"):
                if not al.get(slot):
                    W(f"governance.assets_license.{slot} 缺失（四元许可切割不完整）")

    if enforce_governance:
        for k in ("trademark", "accessibility_floor"):
            if not g.get(k):
                W(f"governance.{k} 缺失")
    if g.get("accessibility_floor") and re.search(r"wcag\s*3\.0", g["accessibility_floor"], re.I):
        W("governance.accessibility_floor: WCAG 3.0 仍为 Working Draft，不得作现行法定合规基线引用")

    for es in g.get("external_standards", []):
        if not es.get("precedence_stack"):
            E(f"external_standards({es.get('domain')}): 缺有序 precedence_stack（多标准并行须定冲突优先级）")
        for st in es.get("precedence_stack", []):
            if not st.get("version"):
                W(f"external_standards({es.get('domain')}): {st.get('name')} 未锁版本号")

    sb = meta.get("signed_by", {}) or {}
    has_steward = bool(meta.get("steward"))
    has_designer = bool(sb.get("designer"))
    has_owner = bool(sb.get("brand_owner"))
    if enforce_governance:
        if scale in ("solo", "club"):
            if not (has_steward or has_designer or has_owner):
                W("尚无签字（meta.steward 或 signed_by 任一签字人）")
        elif scale == "community":
            if not (has_steward or (has_designer and has_owner)):
                W("社区需 Steward 签字或 designer 与 brand_owner 双签")
        elif lifecycle_state == "active":
            if not (has_designer and has_owner):
                E("org active 状态必须 designer 与 brand_owner 双签（meta.signed_by）")

    matrix = list(contrast_matrix(d))
    ok = not local_errs and not (strict and local_warns)
    return {
        "ok": ok,
        "errors": local_errs,
        "warnings": local_warns,
        "contrast_matrix": matrix,
        "summary": {
            "rules": len(rules),
            "invariants": n_inv,
            "beliefs": len(beliefs),
            "principles": len(principles),
            "entities": len(ents),
            "media_profiles": len(d.get("media_profiles", [])),
            "has_foundations": bool(fnd),
            "org_scale": scale,
            "lifecycle_state": lifecycle_state,
            "governance_enforced": enforce_governance,
        },
    }


def _flatten_dtcg(node, prefix="", inherited_type=None, out=None):
    if out is None:
        out = {}
    if not isinstance(node, dict):
        return out
    cur_type = node.get("$type", inherited_type)
    if "$value" in node:
        out[prefix] = {
            "$value": node["$value"],
            "$type": cur_type,
            "$description": node.get("$description", ""),
            "$extensions": node.get("$extensions", {}),
        }
        return out
    for k, v in node.items():
        if k.startswith("$"):
            continue
        child = f"{prefix}.{k}" if prefix else k
        _flatten_dtcg(v, child, cur_type, out)
    return out


def validate_contract(edition_dir, strict=False):
    """Validate triple-friendliness & Figma/Stitch MCP round-trip contract in an edition directory:
    checks tokens.dtcg.json, DESIGN.md, optional tokens.css & components.manifest.json."""
    root = Path(edition_dir)
    local_errs, local_warns = [], []
    E, W = local_errs.append, local_warns.append

    if not root.is_dir():
        E(f"目录不存在：{root}")
        return {"ok": False, "errors": local_errs, "warnings": local_warns, "summary": {}}

    dtcg_path = root / "tokens.dtcg.json"
    design_path = root / "DESIGN.md"
    css_path = root / "tokens.css"
    comp_path = root / "components.manifest.json"

    tokens = {}
    if not dtcg_path.is_file():
        E("缺少 tokens.dtcg.json（数值正本）")
    else:
        try:
            raw = json.loads(dtcg_path.read_text(encoding="utf-8-sig"))
        except Exception as exc:
            E(f"tokens.dtcg.json 解析失败：{exc}")
            raw = {}
        tokens = _flatten_dtcg(raw)
        if not tokens:
            E("tokens.dtcg.json 不含任何有效 $value 令牌")
        for tname, tinfo in tokens.items():
            ttype = tinfo.get("$type")
            if not ttype or ttype not in DTCG_TYPES:
                E(f"tokens.dtcg.json `{tname}`: 缺少或非法 $type（{ttype}）")
            val = tinfo.get("$value")
            vals_to_check = list(val.values()) if isinstance(val, dict) and set(val.keys()) & {"light", "dark"} else [val]
            if isinstance(val, dict) and set(val.keys()) & {"light", "dark"}:
                if not ({"light", "dark"} <= set(val.keys())):
                    W(f"tokens.dtcg.json `{tname}`: 模式键不对称（建议成对提供 light 与 dark）")
            for v in vals_to_check:
                if isinstance(v, str):
                    m = ALIAS_RE.match(v.strip())
                    if m:
                        if m.group(1) not in tokens:
                            E(f"tokens.dtcg.json `{tname}`: 别名引用 {v} 不存在")
                    elif ttype == "color" and not re.fullmatch(r"#[0-9A-Fa-f]{6}([0-9A-Fa-f]{2})?", v.strip()):
                        W(f"tokens.dtcg.json `{tname}`: 颜色值 `{v}` 非标准 hex（Figma Variables 互转建议 hex 或别名）")

    if not design_path.is_file():
        E("缺少 DESIGN.md（语义与 Stitch 契约正本）")
    else:
        dtext = design_path.read_text(encoding="utf-8-sig")
        if not dtext.lstrip().startswith("---"):
            W("DESIGN.md 缺少顶部 YAML frontmatter（建议声明 tokens 入口、org_scale 与 web_baseline）")
        if len(dtext.splitlines()) > 500:
            W("DESIGN.md 超过 500 行（建议渐进式披露，将细则下沉至子文档）")
        if tokens:
            for ref in set(re.findall(r"\{([A-Za-z0-9_.\-]+)\}", dtext)):
                if ref not in tokens:
                    E(f"DESIGN.md 引用了不存在的令牌 {{{ref}}}")

    if css_path.is_file() and tokens:
        ctext = css_path.read_text(encoding="utf-8-sig")
        css_vars = set(CSS_VAR_RE.findall(ctext))
        expected_css = {t.replace(".", "-") for t in tokens}
        missing_in_css = sorted(expected_css - css_vars)
        if missing_in_css and css_vars:
            W(f"tokens.css 未覆盖全部 DTCG 令牌（缺 {len(missing_in_css)} 项，如 --{missing_in_css[0]}）")
        css_vals = {}
        for m in re.finditer(r"--([A-Za-z0-9_-]+)\s*:\s*([^;}{]+);", ctext):
            k = m.group(1)
            v = re.sub(r"\s+", " ", m.group(2).strip()).lower()
            css_vals.setdefault(k, set()).add(v)
        for tname, tinfo in tokens.items():
            ck = tname.replace(".", "-")
            if ck not in css_vals:
                continue
            raw_v = tinfo.get("$value")
            mode_vals = list(raw_v.values()) if isinstance(raw_v, dict) and set(raw_v.keys()) & {"light", "dark"} else [raw_v]
            for mv in mode_vals:
                if not isinstance(mv, (str, int, float)):
                    continue
                s = str(mv).strip()
                am = ALIAS_RE.match(s)
                accepted = set()
                if am:
                    ref_name = am.group(1)
                    accepted.add(f"var(--{ref_name.replace('.', '-')})".lower())
                    ref_tok = tokens.get(ref_name, {}).get("$value")
                    if isinstance(ref_tok, (str, int, float)):
                        accepted.add(str(ref_tok).strip().lower())
                else:
                    accepted.add(s.lower())
                if not (css_vals[ck] & accepted):
                    E(f"tokens.css --{ck}: 数值与 tokens.dtcg.json 漂移（期望 {' 或 '.join(sorted(accepted))}，实际 {', '.join(sorted(css_vals[ck]))}）")

    comp_count = 0
    if comp_path.is_file():
        try:
            cdata = json.loads(comp_path.read_text(encoding="utf-8-sig"))
        except Exception as exc:
            E(f"components.manifest.json 解析失败：{exc}")
            cdata = {}
        comps = cdata.get("components", [])
        comp_count = len(comps)
        for comp in comps:
            cname = comp.get("name", "?")
            if not comp.get("layout"):
                W(f"components.manifest.json `{cname}`: 缺 layout（Auto Layout 盒模型，防 Figma 写入扁平化）")
            for slot, tref in (comp.get("tokens") or {}).items():
                if isinstance(tref, str):
                    clean = tref.strip("{}")
                    if tokens and clean not in tokens:
                        E(f"components.manifest.json `{cname}.{slot}`: 绑定令牌 `{tref}` 不在 tokens.dtcg.json")

    ok = not local_errs and not (strict and local_warns)
    return {
        "ok": ok,
        "errors": local_errs,
        "warnings": local_warns,
        "summary": {
            "tokens": len(tokens),
            "components": comp_count,
            "has_design_md": design_path.is_file(),
            "has_tokens_css": css_path.is_file(),
            "has_components_manifest": comp_path.is_file(),
        },
    }



def _resolve_token_hex(name, tokens, mode="light", depth=0):
    if depth > 8 or name not in tokens:
        return None
    val = tokens[name].get("$value")
    if isinstance(val, dict):
        val = val.get(mode) or val.get("light")
    if not isinstance(val, str):
        return None
    val = val.strip()
    m = ALIAS_RE.match(val)
    if m:
        return _resolve_token_hex(m.group(1), tokens, mode=mode, depth=depth + 1)
    return val if re.fullmatch(r"#[0-9A-Fa-f]{6}", val) else None


def diff_tokens(base_path, incoming_path, brand_path=None):
    """Diff baseline vs incoming tokens.dtcg.json for Figma/Stitch round-trip:
    reports added/removed/changed tokens, blocks raw hex in semantic.*, and re-verifies WCAG 2.2 contrast."""
    local_errs, local_warns = [], []
    E, W = local_errs.append, local_warns.append
    try:
        base_raw = json.loads(Path(base_path).read_text(encoding="utf-8-sig"))
        inc_raw = json.loads(Path(incoming_path).read_text(encoding="utf-8-sig"))
    except Exception as exc:
        return {"ok": False, "errors": [f"JSON 解析失败：{exc}"], "warnings": [], "added": [], "removed": [], "changed": [], "contrast_checks": []}

    base_t = _flatten_dtcg(base_raw)
    inc_t = _flatten_dtcg(inc_raw)

    added = sorted(set(inc_t) - set(base_t))
    removed = sorted(set(base_t) - set(inc_t))
    changed = [
        {"token": k, "old": base_t[k]["$value"], "new": inc_t[k]["$value"]}
        for k in sorted(set(base_t) & set(inc_t))
        if base_t[k]["$value"] != inc_t[k]["$value"]
    ]

    for tname, tinfo in inc_t.items():
        ttype = tinfo.get("$type")
        if not ttype or ttype not in DTCG_TYPES:
            E(f"`{tname}`: 缺少或非法 $type（{ttype}）")
        val = tinfo.get("$value")
        is_mode_dict = isinstance(val, dict) and bool(set(val.keys()) & {"light", "dark"})
        if is_mode_dict and not ({"light", "dark"} <= set(val.keys())):
            W(f"`{tname}`: 明暗模式键不对称")
        vals = list(val.values()) if is_mode_dict else [val]
        for v in vals:
            if isinstance(v, str):
                m = ALIAS_RE.match(v.strip())
                if m:
                    if m.group(1) not in inc_t:
                        E(f"`{tname}`: 别名引用 {v} 不存在")
                elif ttype == "color" and tname.startswith("semantic."):
                    E(f"`{tname}`: 拦截未绑定变量的裸色值 `{v}`（semantic 令牌须引用 primitive 别名）")

    contrast_checks = []
    if "semantic.surface.canvas" in inc_t and "semantic.ink.primary" in inc_t:
        for mode in ("light", "dark"):
            bg = _resolve_token_hex("semantic.surface.canvas", inc_t, mode=mode)
            fg = _resolve_token_hex("semantic.ink.primary", inc_t, mode=mode)
            if fg and bg:
                ratio = contrast_ratio(fg, bg)
                passed = ratio >= 4.5
                contrast_checks.append({"mode": mode, "pair": "semantic.ink.primary / semantic.surface.canvas", "fg": fg, "bg": bg, "ratio": round(ratio, 3), "ok": passed})
                if not passed:
                    E(f"WCAG 2.2 对比度退化（{mode}）：semantic.ink.primary({fg}) on canvas({bg}) = {ratio:.2f}:1 < 4.5:1")

    if brand_path:
        try:
            brand_data = json.loads(Path(brand_path).read_text(encoding="utf-8-sig"))
            for fg, bg, ratio, grade in contrast_matrix(brand_data):
                if grade == "FAIL":
                    E(f"brand.json 对比度失败：{fg} on {bg} = {ratio:.2f}:1")
        except Exception as exc:
            W(f"读取 brand.json 失败：{exc}")

    return {
        "ok": not local_errs,
        "errors": local_errs,
        "warnings": local_warns,
        "added": added,
        "removed": removed,
        "changed": changed,
        "contrast_checks": contrast_checks,
    }

def main(path, strict=False, release_check=False, fmt="text", contract=False):
    errs.clear()
    warns.clear()
    if contract:
        res = validate_contract(path, strict=strict)
    else:
        try:
            with open(path, encoding="utf-8-sig") as stream:
                d = json.load(stream)
        except Exception as ex:
            if fmt == "json":
                print(json.dumps({"ok": False, "errors": [f"FATAL cannot parse JSON: {ex}"], "warnings": []}, ensure_ascii=False))
            else:
                print("FATAL cannot parse JSON:", ex)
            return 1
        res = validate_brand(d, strict=strict, release_check=release_check)

    errs.extend(res["errors"])
    warns.extend(res["warnings"])

    if fmt == "json":
        print(json.dumps(res, ensure_ascii=False))
        return 0 if res["ok"] else 1

    s = res["summary"]
    if contract:
        print(f"契约检查 · 令牌 {s.get('tokens', 0)} 条 · 组件蓝图 {s.get('components', 0)} 个")
    else:
        f_flag = "已含设计基础" if s.get("has_foundations") else "缺 foundations"
        g_flag = "已启发布门禁" if s.get("governance_enforced") else "候选期(仅验设计)"
        print(
            f"规则 {s.get('rules', 0)} 条（invariant {s.get('invariants', 0)}）· "
            f"信念 {s.get('beliefs', 0)} · 原则 {s.get('principles', 0)} · "
            f"实体 {s.get('entities', 0)} · 媒介档案 {s.get('media_profiles', 0)} · {f_flag} · {g_flag}"
        )
    for m in res["errors"]:
        print("ERROR  ", m)
    for m in res["warnings"]:
        print("WARN   ", m)
    print("PASS" if res["ok"] else "FAIL")
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    argv = sys.argv[1:]
    if not argv or "-h" in argv or "--help" in argv:
        print(__doc__)
        sys.exit(2)
    strict_flag = "--strict" in argv
    release_flag = "--release-check" in argv
    contract_flag = "--contract" in argv
    fmt_val = "text"
    target = None
    i = 0
    while i < len(argv):
        if argv[i] == "--format" and i + 1 < len(argv):
            fmt_val = argv[i + 1]
            i += 2
            continue
        if argv[i].startswith("--format="):
            fmt_val = argv[i].split("=", 1)[1]
            i += 1
            continue
        if argv[i] in ("--strict", "--release-check", "--contract"):
            i += 1
            continue
        target = argv[i]
        i += 1
    if not target:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(target, strict=strict_flag, release_check=release_flag, fmt=fmt_val, contract=contract_flag))
