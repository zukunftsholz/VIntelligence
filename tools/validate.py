#!/usr/bin/env python3
"""Optional Brand Spine index validator. Zero dependencies (Python 3.8+).
Usage: python validate.py brand.json [--strict]
Exit code 0 = pass, 1 = errors (warnings don't fail unless --strict)."""
import json, re, sys

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

SPEC = 'brand-spine/3.0'
TIERS = {"invariant", "strong", "flexible"}
DOMAINS = ["NAM", "LOGO", "COL", "TYP", "IMG", "ICO", "MOT", "SND", "VOI", "CMP"]
VAGUE = ["现代", "简洁", "直观", "专业", "年轻", "有活力", "高端", "科技感", "友好", "极致", "大气",
         "高级", "时尚", "大方", "优雅", "清新",
         "modern", "clean", "intuitive", "professional", "sleek", "premium", "vibrant", "friendly", "innovative"]
UI_WORDS = ["按钮", "悬停", "hover", "断点", "breakpoint", "内边距", "padding", "margin", "组件", "component",
            "表单", "输入框", "状态色", "栅格", "grid column", "z-index", "tooltip", "modal", "弹窗", "导航栏",
            "focus ring", "aria-", "ms ease", "easing", "px 圆角"]
# Operational entity relations.
RELATIONS = {"master", "endorsed", "affiliated", "badged", "community-open", "independent", "cobrand"}
INHERITS = {"full", "core", "intent", "none"}
SPDX_FONT_OK = re.compile(r"^(OFL-1\.1(-RFN|-no-RFN)?|Apache-2\.0|MIT|CC0-1\.0|GPL-.*|BSD-.*|LicenseRef-[A-Za-z0-9.\-]+)$")
HEX_RE = re.compile(r"#[0-9A-Fa-f]{6}\b")
RULE_BUDGETS = {"solo": (15, 4), "club": (25, 6), "community": (40, 8), "org": (40, 8)}
LIFECYCLE_STATES = ("seed", "candidate", "pilot", "active", "archived")
MAX_RULE_CHARS = 60

errs, warns = [], []
E = lambda m: errs.append(m)
W = lambda m: warns.append(m)

def rel_lum(hex_str):
    h = hex_str.lstrip("#")
    rgb = [int(h[i:i+2], 16) / 255.0 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]

def contrast_ratio(c1, c2):
    l1, l2 = rel_lum(c1), rel_lum(c2)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)

def contrast_matrix(d):
    for pair in d.get("assets", {}).get("contrast_pairs", []):
        fg, bg = pair.get("fg", ""), pair.get("bg", "")
        if not all(isinstance(c, str) and HEX_RE.fullmatch(c) for c in (fg, bg)):
            continue
        ratio = contrast_ratio(fg, bg)
        if ratio < float(pair.get("min_ratio", 4.5)):
            grade = "FAIL"
        else:
            grade = "PASS AAA" if ratio >= 7 else "PASS AA" if ratio >= 4.5 else "PASS LARGE"
        yield fg, bg, ratio, grade

def check_basis(item, key, targets):
    ident = item.get('id', '?')
    source = item.get('source', '')
    refs = item.get(key, [])
    if not isinstance(refs, list) or not all(isinstance(r, str) and r.strip() for r in refs):
        E(f"{ident}: {key} 须为 ID 列表")
        return []
    if not refs and not (isinstance(source, str) and source.strip()):
        E(f"{ident}: 缺依据，提供 source 定位或 {key} 引用")
    for ref in refs:
        if ref not in targets:
            E(f"{ident}: {key} 指向不存在的 ID {ref}")
    return refs

def main(path, strict):
    errs.clear()
    warns.clear()
    try:
        with open(path, encoding="utf-8-sig") as stream:
            d = json.load(stream)
    except Exception as ex:
        print("FATAL cannot parse JSON:", ex); return 1

    if d.get("$spec") != SPEC:
        E('$spec 必须为 ' + SPEC)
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

    # ---- Optional human decisions ----
    intent = d.get("intent", {})
    if intent.get("purpose") and len(intent["purpose"]) > 60: W("intent.purpose 过长（建议 ≤ 40 字）")

    beliefs = {b.get("id"): b for b in intent.get("beliefs", [])}
    for i, b in beliefs.items():
        if not i: E("信念缺 id")
        if not b.get("statement"): E(f"{i}: statement 为空")
        if not b.get("over") or not re.search(r"(而非|宁可|胜过|over|rather than)", b["over"]):
            E(f"{i}: 缺取舍句（over 须含「而非/宁可/胜过/over/rather than」）")
        if b.get("status") == "inferred": W(f"{i}: 信念为 inferred，需人确认")
    for p in intent.get("personality", []):
        if not (isinstance(p.get("position"), int) and 1 <= p["position"] <= 5):
            E(f"personality {p.get('axis')} position 须为 1–5")
    if intent.get("differentiator") and not intent["differentiator"].get("test"):
        W("differentiator.test 缺失：异于同类的一条可测试差异")

    # ---- L1 Principles ----
    principles = {p.get("id"): p for p in d.get("principles", [])}
    used_beliefs = set()
    for i, p in principles.items():
        if not i: E("原则缺 id")
        for k in ("statement", "so_that", "not_that"):
            if not p.get(k): E(f"{i}: 缺 {k}")
        used_beliefs.update(check_basis(p, 'because', beliefs))
    for b in beliefs:
        if b not in used_beliefs: W(f"信念 {b} 未被任何原则引用（孤儿信念）")

    # ---- L2 Identity ----
    rules, seen = {}, set()
    used_principles = set()
    for dom, lst in d.get("identity", {}).items():
        if dom not in DOMAINS: E(f"未知要素域 {dom}"); continue
        for r in lst:
            rid = r.get("id", "?")
            if rid in seen: E(f"规则 ID 重复 {rid}")
            seen.add(rid); rules[rid] = r
            if not rid.startswith(dom + "-"): E(f"{rid}: ID 前缀应为 {dom}-")
            if r.get("tier") not in TIERS: E(f"{rid}: tier 非法")
            if not r.get("rule"): E(f"{rid}: rule 为空"); continue
            if not r.get("test"): E(f"{rid}: 缺 test")
            if len(r["rule"]) > MAX_RULE_CHARS: W(f"{rid}: rule 超过 {MAX_RULE_CHARS} 字")
            used_principles.update(check_basis(r, 'why', principles))
            txt = r["rule"].lower()
            for v in VAGUE:
                if v in txt: E(f"{rid}: rule 含模糊词「{v}」（量化进 test 或删除）")
            if dom != "LOGO":
                for u in UI_WORDS:
                    if u.lower() in txt: E(f"{rid}: rule 含 UI 词「{u}」（须剥离）")
            for u in UI_WORDS:
                if u.lower() in (r.get("test", "")).lower() and dom != "LOGO": W(f"{rid}: test 含 UI 词「{u}」")
            if re.search(r"(应当|尽量|力求|务必|切记)", r["rule"]): W(f"{rid}: 请用祈使句，避免「应当/尽量/务必」")
    for p in principles:
        if p not in used_principles: W(f"原则 {p} 未被任何规则引用")

    n_inv = sum(1 for r in rules.values() if r.get("tier") == "invariant")
    if len(rules) > max_rules: E(f"规则总数 {len(rules)} > {max_rules}")
    if n_inv > max_invariant: E(f"invariant {n_inv} > {max_invariant}")
    if n_inv == 0: E("至少需要 1 条 invariant（识别性最小集合）")
    for must in ("LOGO", "COL", "TYP", "VOI"):
        if not d.get("identity", {}).get(must): E(f"要素域 {must} 为空（必答域）")

    # MOT static/reduced-motion feasibility gate (R2)
    mots = d.get("identity", {}).get("MOT", [])
    if mots:
        mot_text = " ".join((m.get("rule", "") + " " + m.get("test", "")) for m in mots).lower()
        if not re.search(r"(静态|静止|减弱动效|reduced-motion|static|关闭动效)", mot_text):
            E("MOT 定义了动效规则但缺静态/减弱动效替代（WCAG 2.2 SC 2.3.3 门禁）")

    # ---- L3 Expression ----
    for x in d.get("expression", []):
        for u in x.get("uses", []):
            if u not in rules: E(f"expression {x.get('id')}: 引用不存在的规则 {u}")

    # ---- Architecture (entities / orthogonal visual inheritance / lifecycle) ----
    arch = d.get("architecture", {})
    ents = arch.get("entities", [])
    if not ents and scale != "solo": E("architecture.entities 缺失（至少声明主品牌）")
    masters = [e for e in ents if e.get("relation") == "master"]
    if ents and len(masters) != 1: E(f"必须恰有 1 个 master，当前 {len(masters)}")
    eids = set()
    for e in ents:
        eid = e.get("id", "?")
        if eid in eids: E(f"实体 ID 重复 {eid}")
        eids.add(eid)
        rel, inh = e.get("relation"), e.get("inherits")
        if rel not in RELATIONS: E(f"{eid}: relation 非法（{rel}）"); continue
        if inh not in INHERITS: E(f"{eid}: inherits 非法（{inh}）"); continue
        for k in ("type", "naming", "approval"):
            if not e.get(k): E(f"{eid}: 缺 {k}")
        if rel == "master" and inh != "full": E(f"{eid}: master 必须 inherits=full")
        if rel == "endorsed" and inh not in ("full", "core", "none"):
            E(f"{eid}: endorsed 仅允许 full/core（视觉计划）或 none（伞状 House-of-Brands）")
        if rel == "affiliated":
            if inh != "core": E(f"{eid}: affiliated（官方分会）必须 inherits=core")
            if str(e.get("approval", "")).lower() in ("none", "无需批准", "no"):
                E(f"{eid}: affiliated 不得免审批（防商标法裸许可，须签书面协议并留撤销权）")
        if rel == "badged" and inh != "none": E(f"{eid}: badged（认证/生态徽章）必须 inherits=none")
        if rel == "community-open" and not (e.get("open_asset") or e.get("marker")):
            E(f"{eid}: community-open 须声明独立社区开放标（open_asset）或划界规则（marker）")
        if rel == "independent" and inh not in ("intent", "none"):
            E(f"{eid}: independent 仅允许 intent/none")
        if rel == "cobrand" and not e.get("lockup"): E(f"{eid}: cobrand 须声明 lockup 并置规则")
        for mk in ([e["marker"]] if e.get("marker") else []) + e.get("lockup_rules", []):
            if mk not in rules: E(f"{eid}: 引用不存在的规则 {mk}")

    stages = arch.get("lifecycle", [])
    if not stages and scale != "solo": W("architecture.lifecycle 缺失（须显式声明阶段与托管/视觉关系）")
    for s in stages:
        if s.get("relation") not in RELATIONS | {"none"}: E(f"lifecycle {s.get('stage')}: relation 非法")
        if s.get("inherits") not in INHERITS | {"-"}: E(f"lifecycle {s.get('stage')}: inherits 非法")
    flows = arch.get("processes", {})
    if scale != "solo":
        for k in ("exception", "audit", "rfc", "onboarding"):
            if not flows.get(k): W(f"architecture.processes.{k} 缺失")

    # ---- Assets & Feasibility Gates (R1/R2/R4) ----
    assets = d.get("assets", {})
    declared_hex = set()
    for c in assets.get("colors", []):
        for hk in ("hex", "dark_hex"):
            hv = c.get(hk)
            if hv:
                if not re.fullmatch(r"#[0-9A-Fa-f]{6}", hv): E(f"颜色 {c.get('name')}.{hk}: hex 非法（{hv}）")
                else: declared_hex.add(hv.lower())
        pr = c.get("print_ref")
        if isinstance(pr, dict) and pr.get("cmyk") and not pr.get("icc_profile"):
            E(f"颜色 {c.get('name')}: 禁止裸 CMYK（{pr['cmyk']}），须绑定 icc_profile（如 FOGRA51/CGATS21_CRPC6）")
        if isinstance(pr, dict) and re.search(r"pantone", json.dumps(pr, ensure_ascii=False), re.I) and not pr.get("lab"):
            W(f"颜色 {c.get('name')}: 依赖 Pantone 且缺设备无关 Lab 锚点（注意 Adobe 2022 后 Pantone 付费墙）")

    # Real WCAG 2.2 luminance contrast verification
    pairs = assets.get("contrast_pairs", [])
    if not pairs: W("assets.contrast_pairs 缺失（建议至少验证主色在浅/深底的 WCAG 2.2 对比度）")
    for idx, cp in enumerate(pairs, 1):
        fg, bg, mn = cp.get("fg", ""), cp.get("bg", ""), cp.get("min_ratio", 4.5)
        if not (re.fullmatch(r"#[0-9A-Fa-f]{6}", fg) and re.fullmatch(r"#[0-9A-Fa-f]{6}", bg)):
            E(f"contrast_pairs[{idx}]: fg/bg 非法 hex"); continue
        ratio = contrast_ratio(fg, bg)
        if ratio < float(mn):
            E(f"contrast_pairs[{idx}] ({cp.get('context','')}): {fg} on {bg} 实算对比度 {ratio:.3f}:1 < 要求 {mn}:1（可行性门禁失败，请修改 L2 色板）")

    declared_fonts = set()
    for t in assets.get("typefaces", []):
        if t.get("name"): declared_fonts.add(t["name"].lower())
        lic = t.get("license", "")
        if not lic: W(f"字体 {t.get('name')}: 缺许可证")
        elif not SPDX_FONT_OK.match(lic):
            W(f"字体 {t.get('name')}: 许可「{lic}」非标准 SPDX ID（如 OFL-1.1 / OFL-1.1-RFN / OFL-1.1-no-RFN / Apache-2.0）")
        if t.get("embeddable") is False:
            E(f"字体 {t.get('name')}: 禁止嵌入 PDF/EPUB（违反出版准入闸门）")

    # ---- Media Profiles Shadow-Brand Guard (R1/R2) ----
    for mp in d.get("media_profiles", []):
        mpid = mp.get("id", "?")
        for rid in mp.get("compiles_from", []):
            if rid not in rules: E(f"media_profiles {mpid}: 引用不存在的规则 {rid}")
        blob = json.dumps(mp, ensure_ascii=False)
        for hx in HEX_RE.findall(blob):
            if declared_hex and hx.lower() not in declared_hex:
                E(f"media_profiles {mpid}: 含未在 assets.colors 声明的色值 {hx}（媒介档案不得新增品牌色）")

    # ---- L4 Governance (Four-Way Licensing Split + External Standards Stack) ----
    g = d.get("governance", {})
    al = g.get("assets_license")
    if not al:
        W("governance.assets_license 缺失")
    elif isinstance(al, str):
        # Catch dangerous "Logo: CC BY / CC0" pattern (R4)
        if re.search(r"(标识|logo|商标)[^;；。\n]{0,20}(cc[\s\-]?by|cc0)", al, re.I):
            E("governance.assets_license: 受限主标识严禁套用 CC BY / CC0（改用可撤销商标政策或 Debian 双标分轨）")
    elif isinstance(al, dict):
        marks = al.get("marks", "")
        if not marks: E("governance.assets_license.marks 缺失")
        elif re.search(r"(cc[\s\-]?by|cc0)", marks, re.I) and not re.search(r"(禁用|不适用|排除|双标|open[\s\-]?use|仅开放标)", marks, re.I):
            E("governance.assets_license.marks: 受限主标识严禁套用 CC BY / CC0（改用可撤销商标政策或双标分轨）")
        for slot in ("content", "fonts", "code_tokens"):
            if not al.get(slot): W(f"governance.assets_license.{slot} 缺失（四元许可切割不完整）")

    for k in ("trademark", "accessibility_floor"):
        if not g.get(k): W(f"governance.{k} 缺失")
    if g.get("accessibility_floor") and re.search(r"wcag\s*3\.0", g["accessibility_floor"], re.I):
        W("governance.accessibility_floor: WCAG 3.0 仍为 Working Draft，不得作现行法定合规基线引用")

    for es in g.get("external_standards", []):
        if not es.get("precedence_stack"):
            E(f"external_standards({es.get('domain')}): 缺有序 precedence_stack（多标准并行须定冲突优先级）")
        for st in es.get("precedence_stack", []):
            if not st.get("version"): W(f"external_standards({es.get('domain')}): {st.get('name')} 未锁版本号")

    # ---- Design Foundations Consistency ----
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

    sb = meta.get("signed_by", {})
    has_steward = bool(meta.get("steward"))
    has_designer = bool(sb.get("designer"))
    has_owner = bool(sb.get("brand_owner"))
    if scale == "solo":
        if not (has_steward or has_designer or has_owner): W("尚无签字（meta.steward 或 signed_by 任一签字人）")
    elif scale == "club":
        if not (has_steward or has_designer or has_owner): W("尚无签字（meta.steward 或 signed_by）")
    elif scale == "community":
        if not (has_steward or (has_designer and has_owner)): W("社区需 Steward 签字或 designer 与 brand_owner 双签")
    elif lifecycle_state == "active":
        if not (has_designer and has_owner): E("org active 状态必须 designer 与 brand_owner 双签（meta.signed_by）")

    f_flag = "已含设计基础" if fnd else "缺 foundations"
    print(f"规则 {len(rules)} 条（invariant {n_inv}）· 信念 {len(beliefs)} · 原则 {len(principles)} · 实体 {len(ents)} · 媒介档案 {len(d.get('media_profiles', []))} · {f_flag}")
    for m in errs: print("ERROR  ", m)
    for m in warns: print("WARN   ", m)
    ok = not errs and not (strict and warns)
    print("PASS" if ok else "FAIL")
    return 0 if ok else 1

if __name__ == "__main__":
    if len(sys.argv) < 2: print(__doc__); sys.exit(2)
    sys.exit(main(sys.argv[1], "--strict" in sys.argv))
