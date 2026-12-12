#!/usr/bin/env python3
"""Brand Spine · 余料引导分流 (residue triage). Zero dependencies.

先过门禁（核心品牌系统已确立），再将稿件余料拆分→分类→清洗→归层，
并按盲区目录查漏。台账（residue.json）记录片段去向，brand.json 保存被引用的结构化规则。

  gate    BRAND                       检查核心是否已确立
  init    BRAND INPUT -o LEDGER       拆片段、预分类、识别疑似已覆盖片段
  status  LEDGER                      进度、额度与盲区覆盖
  next    LEDGER [-n 5]               取下一批待处理片段（附引导问题）
  confirm LEDGER [IDS..|--all]        确认已覆盖片段
  split   LEDGER ID TEXT [TEXT..]     将复合片段拆为多个原子片段
  place   LEDGER ID --ref REF[,REF]   写入 brand.json 的 REF 后登记归层
  park    LEDGER [IDS..|--bucket B] --to product|editorial|ops   非品牌但有价值：转存下游
  drop    LEDGER [IDS..|--bucket B] --why noise|dup|history|other
  conflict LEDGER ID --with REF --note TXT   标记与核心冲突（暂不裁决）
  blind   LEDGER [-n 5] [--area A]    取下一批内部核对项
  answer  LEDGER BS-ID (--placed REF | --na REASON | --defer OWNER)
  verify  LEDGER                      检查一致性与完成度（完成返回 0）
  export  LEDGER -o DIR               导出下游待办与余料报告
"""
import argparse, contextlib, io, json, os, re, sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import validate as V

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

CATALOG = os.path.join(HERE, "..", "catalog", "blindspots.json")
OPEN_STATES = {"open", "suggest-covered", "conflict"}

# ---------------------------------------------------------------- io
def load(p):
    with open(p, encoding="utf-8-sig") as f:
        return json.load(f)

def save(p, d):
    with open(p, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=2)

def brand_of(L, lpath):
    bp = L["brand"]
    if not os.path.isabs(bp):
        bp = os.path.join(os.path.dirname(os.path.abspath(lpath)), bp)
    return bp, load(bp)

def die(msg, code=2):
    print("ERROR", msg); sys.exit(code)

# ---------------------------------------------------------------- gate
def gate_problems(path):
    d = load(path)
    problems = list(V.validate_brand(d, strict=False)["errors"])
    meta = d.get("meta", {})
    sb = meta.get("signed_by", {})
    scale = meta.get("org_scale", "solo")
    steward = bool(meta.get("steward"))
    both = bool(sb.get("designer") and sb.get("brand_owner"))
    if scale in ("solo", "club"):
        signed = steward or bool(sb.get("designer") or sb.get("brand_owner"))
    elif scale == "community":
        signed = steward or both
    else:
        signed = both if meta.get("lifecycle_state", "candidate") == "active" else (steward or both)
    if not signed and meta.get("lifecycle_state", "candidate") != "candidate":
        problems.append("签字门禁未满足（meta.steward 或按组织规模要求签字）")
    inferred = [b["id"] for b in d.get("intent", {}).get("beliefs", []) if b.get("status") == "inferred"]
    inferred += [p["id"] for p in d.get("principles", []) if p.get("status") == "inferred"]
    if inferred:
        problems.append("核心含未确认推断项: " + ", ".join(inferred))
    if scale != "solo" and not d.get("architecture", {}).get("entities"):
        problems.append("尚未声明实体架构（architecture.entities）")
    return problems

def cmd_gate(a):
    ps = gate_problems(a.brand)
    if ps:
        print("门禁未通过，核心品牌系统尚未确立，先解决:")
        for p in ps: print("  ✗", p)
        print("\n原因：余料须挂靠在稳定核心上，否则归层缺少可追溯锚点。")
        return 1
    print("门禁通过，可开始余料分流。候选通过不代表签字或正式投用。")
    return 0

# ---------------------------------------------------------------- ref index
def ref_index(d):
    idx = {}
    for dom, lst in d.get("identity", {}).items():
        for r in lst: idx[r["id"]] = "L2"
    for p in d.get("principles", []): idx[p["id"]] = "L1"
    it = d.get("intent", {})
    for k in ("beliefs", "refusals", "audiences"):
        for x in it.get(k, []): idx[x["id"]] = "L0"
    if it.get("differentiator", {}).get("test"): idx["intent.differentiator"] = "L0"
    for x in d.get("expression", []): idx[x["id"]] = "L3"
    for mp in d.get("media_profiles", []): idx[mp["id"]] = "PROFILE"
    for wk, wv in d.get("web_interaction", {}).items():
        if wv: idx["web_interaction." + wk] = "WEB"
    for fk, fv in d.get("foundations", {}).items():
        if fv: idx["foundations." + fk] = "FOUNDATION"
    ar = d.get("architecture", {})
    for e in ar.get("entities", []): idx[e["id"]] = "ARCH"
    for s in ar.get("lifecycle", []): idx["lifecycle." + s["stage"]] = "ARCH"
    for k, v in ar.get("processes", {}).items():
        if v: idx["processes." + k] = "ARCH"
    for k, v in d.get("governance", {}).items():
        if v: idx["governance." + k] = "L4"
        if k == "assets_license" and isinstance(v, dict):
            for sk, sv in v.items():
                if sv: idx["governance.assets_license." + sk] = "L4"
        if k == "external_standards" and isinstance(v, list):
            for es in v:
                if es.get("domain"): idx["governance.external_standards." + es["domain"]] = "L4"
    for c in d.get("assets", {}).get("colors", []):
        if c.get("name"): idx["assets.colors." + c["name"]] = "ASSET"
    for t in d.get("assets", {}).get("typefaces", []):
        if t.get("name"): idx["assets.typefaces." + t["name"]] = "ASSET"
    for g in d.get("assets", {}).get("logos", []):
        if g.get("file"): idx["assets.logos." + g["file"]] = "ASSET"
    return idx

# ---------------------------------------------------------------- init heuristics
UI_KW = ["按钮", "输入框", "下拉", "模态", "toast", "tab", "组件", "悬停", "按下态", "禁用态", "hover", "focus",
         "焦点环", "aria", "栅格", "断点", "内边距", "间距", "8pt", "圆角", "卡片", "列栅格", "移动端", "字号",
         "行宽", "深色模式", "页面过渡", "微交互", "ease", "h1", "h2", "h3", "成功", "警告", "错误", "状态", "页面最大宽度"]
NOISE_KW = ["以用户为中心", "设计即沟通", "简单即是美", "用户第一", "卓越", "切记", "务必牢记", "极致", "灵魂",
            "历经", "迭代", "前言", "致力于", "力求"]
INTENT_KW = ["价值观", "我们相信", "宁可", "绝不", "不做", "使命", "愿景", "透明", "开放", "协作", "理念", "让数据发光"]
BRAND_KW = ["logo", "标识", "主色", "辅色", "字体", "插画", "摄影", "图标", "文案", "语气", "留白", "称呼", "片头",
            "周边", "变体", "商标", "许可", "对比度", "品牌", "感叹号", "我们说话"]
EDIT_KW = ["标点", "引号", "参考文献", "引注", "bibtex", "gb/t", "cmos", "diataxis", "diátaxis", "clreq", "jlreq",
           "isbn", "issn", "doi", "citation.cff", "credit", "epub", "pdf/x", "pdf/ua", "出血", "bleed", "icc"]
HINTS = {
    "BRAND": "多半归 L2 规则卡（或 L3/L4/assets）；先四步清洗",
    "INTENT": "只核对已有的人类决定；隔离散文不进 L0/L1，不要求补写企业文化",
    "UI": "不属品牌：先做信号检查，无信号则转存 product",
    "EDITORIAL": "出版/编辑/排版惯例：外部标准归 L4 引用栈，工艺进 media_profiles，通用细则转存 editorial",
    "NOISE": "多半可丢弃；若含意图信号先转入 INTENT",
    "OTHER": "多半属治理或运营：归 L4 或转存 ops",
    "UNSORTED": "需人工判别（用五个判别问题）",
}

UI_SAFE_ZH = ("错误示范", "静态状态", "法律状态", "候选状态", "成功案例", "状态评估")

def _has_ui_kw(text):
    scrubbed = text
    for safe in UI_SAFE_ZH:
        scrubbed = scrubbed.replace(safe, "")
    low = scrubbed.lower()
    for k in UI_KW:
        if k.isascii():
            if re.search(rf"(?<![a-z0-9_-]){re.escape(k)}(?![a-z0-9_-])", low):
                return True
        elif k in low:
            return True
    return False

def classify(t):
    s = t.lower()
    if any(k in s for k in NOISE_KW): return "NOISE"
    if V._match_vague(t) and not re.search(r"\d|#", s) and not _has_ui_kw(t):
        return "NOISE"
    if _has_ui_kw(t): return "UI"
    if any(k in s for k in EDIT_KW): return "EDITORIAL"
    if any(k in s for k in INTENT_KW): return "INTENT"
    if any(k in s for k in BRAND_KW): return "BRAND"
    if any(k in s for k in ["社区", "政策", "/trademark", "不得售卖"]): return "OTHER"
    return "UNSORTED"

def toks(s):
    s = s.lower()
    t = set(re.findall(r"#[0-9a-f]{6}", s))
    t |= set(re.findall(r"[a-z][a-z0-9\-]{2,}", s))
    t |= set(re.findall(r"\d+(?:\.\d+)?", s))
    for run in re.findall(r"[\u4e00-\u9fff]+", s):
        t |= {run[i:i + 2] for i in range(len(run) - 1)}
    return t

def fragments(text):
    out, heading = [], ""
    for ln in text.splitlines():
        s = ln.strip()
        if not s: continue
        m = re.match(r"^#+\s*(.*)", s)
        if m: heading = m.group(1); continue
        s = re.sub(r"^[-*>\s]+", "", s)
        s = re.sub(r"^\d+[\.\)]\s+", "", s)
        merged, buf = [], ""
        for p in re.split(r"(?<=[。；])", s):
            buf += p
            if buf.count('"') % 2 == 0:  # 引号未闭合则继续合并，避免切断示例句
                merged.append(buf); buf = ""
        if buf: merged.append(buf)
        for p in merged:
            p = p.strip()
            if len(p) >= 4: out.append((heading, p))
    return out

def cmd_init(a):
    ps = gate_problems(a.brand)
    if ps and not a.force:
        print("门禁未通过，拒绝开始余料分流（--force 可跳过，不推荐）:")
        for p in ps: print("  ✗", p)
        return 1
    d = load(a.brand)
    core = {k: d.get(k) for k in ("intent", "principles", "identity", "architecture", "governance", "assets", "expression")}
    ctoks = toks(json.dumps(core, ensure_ascii=False))
    text = open(a.input, encoding="utf-8-sig").read()
    items = []
    for i, (sec, frag) in enumerate(fragments(text), 1):
        ft = toks(frag)
        cov = (len(ft & ctoks) / len(ft)) if ft else 0
        it = {"id": f"F{i:03d}", "section": sec, "text": frag, "bucket": classify(frag),
              "status": "open", "refs": [], "note": ""}
        if len(ft) >= 4 and cov >= 0.7:
            it["status"] = "suggest-covered"; it["note"] = f"与核心 token 重合 {cov:.0%}，疑似已覆盖"
        items.append(it)
    L = {"$spec": "brand-spine-residue/1.0",
         "brand": os.path.relpath(os.path.abspath(a.brand), os.path.dirname(os.path.abspath(a.output))),
         "source": a.input, "core_version": d.get("meta", {}).get("version"), "items": items, "blindspots": {}}
    save(a.output, L)
    c = Counter(i["bucket"] for i in items); s = Counter(i["status"] for i in items)
    print(f"已拆出 {len(items)} 个片段 → {a.output}")
    print("预分类:", ", ".join(f"{k} {v}" for k, v in c.most_common()))
    print(f"疑似已被核心覆盖: {s.get('suggest-covered', 0)} 条（请先 confirm）")
    print("下一步: triage.py next", a.output)
    return 0

# ---------------------------------------------------------------- views
def applicable_blindspots(d, L):
    cat = load(CATALOG)
    rels = {e.get("relation") for e in d.get("architecture", {}).get("entities", [])}
    prof = d.get("meta", {}).get("profile", "community")
    scale_order = {"solo": 0, "club": 1, "community": 2, "org": 3}
    scale = d.get("meta", {}).get("org_scale", "solo")
    current_scale = scale_order.get(scale, 0)
    out = []
    for b in cat["items"]:
        ap = b["applies"]
        ok = "always" in ap or f"profile:{prof}" in ap or any(x.startswith("entity:") and x[7:] in rels for x in ap)
        minimum = scale_order.get(b.get("min_scale", "solo"), 0)
        ok = ok and minimum <= current_scale
        if ok: out.append(b)
    order = {a: i for i, a in enumerate(cat["area_order"])}
    out.sort(key=lambda b: (order.get(b["area"], 99), b["id"]))
    return out

def bs_state(L, bid):
    return L["blindspots"].get(bid, {"status": "open"})["status"]

def cmd_status(a):
    L = load(a.ledger); bp, d = brand_of(L, a.ledger)
    its = L["items"]; c = Counter(i["status"] for i in its)
    live = [i for i in its if i["status"] != "split"]
    done = sum(v for k, v in c.items() if k in ("placed", "parked", "dropped", "covered"))
    print(f"余料片段 {len(live)}: 已归层 {c['placed']} · 已覆盖 {c['covered']} · 转存下游 {c['parked']} · 丢弃 {c['dropped']} · "
          f"待处理 {c['open']} · 待确认覆盖 {c['suggest-covered']} · 冲突 {c['conflict']}")
    print(f"进度: {done}/{len(live)} ({(done / len(live) if live else 1):.0%})")
    nrules = sum(len(v) for v in d.get("identity", {}).values())
    ninv = sum(1 for v in d.get("identity", {}).values() for r in v if r.get("tier") == "invariant")
    max_rules, max_inv = V.RULE_BUDGETS[d.get('meta', {}).get('org_scale', 'solo')]
    print(f"规则额度: {nrules}/{max_rules}（剩 {max_rules - nrules}）· invariant {ninv}/{max_inv}（剩 {max_inv - ninv}）")
    bsl = applicable_blindspots(d, L); bc = Counter(bs_state(L, b["id"]) for b in bsl)
    print(f"内部核对 {len(bsl)}: 已补入 {bc['answered']} · 不适用 {bc['na']} · 搁置 {bc['deferred']} · 待核 {bc['open']}")
    by = defaultdict(lambda: [0, 0])
    for b in bsl:
        by[b["area"]][1] += 1
        if bs_state(L, b["id"]) != "open": by[b["area"]][0] += 1
    print("  分域: " + " ".join(f"{k} {v[0]}/{v[1]}" for k, v in by.items()))
    lay = Counter()
    for i in its:
        if i["status"] == "placed":
            for r in i["refs"]: lay[ref_index(d).get(r, "?")] += 1
    if lay: print("归层分布: " + " ".join(f"{k} {v}" for k, v in lay.items()))
    return 0

QUESTIONS = {
    "BRAND": ["规则如何验收（test）？能定位原件或样张（source），或引用已确认原则（why）吗？",
              "是否复合句？是 → split；是否已被核心规则覆盖？是 → confirm/drop"],
    "INTENT": ["哪处作品受此决定影响？有无确认记录？",
               "是否改变已签字核心？是 → 按规模与阶段确认并复签（core change）"],
    "UI": ["信号检查：它在 Logo/插画/海报等非界面物件中也成立吗？有原件或已确认原则支持吗？",
           "皆是 → 去掉 px 与组件名重写后 place；否则 park --to product"],
    "EDITORIAL": ["属跨媒介身份决策（→ L2）、外部标准引用/偏离（→ L4），还是印刷/数字出版工艺（→ media_profiles）？",
                  "通用语法/标点/引注/Diátaxis 细则 → park --to editorial"],
    "NOISE": ["删掉后产出是否改变？否 → drop --why noise；含意图信号先 split 取出"],
    "OTHER": ["属治理/授权/流程（→ L4 或 architecture.processes）还是运营细节（→ park --to ops）？"],
    "UNSORTED": ["五个判别问题：重复？不可检验？无屏幕仍成立？属价值观？仅在界面成立？"],
}

def cmd_next(a):
    L = load(a.ledger)
    sc = [i for i in L["items"] if i["status"] == "suggest-covered"]
    if sc and not a.bucket:
        print(f"有 {len(sc)} 条疑似已覆盖，先集中确认:")
        for i in sc[:10]: print(f"  [{i['id']}] {i['text']}   ({i['note']})")
        print("→ triage.py confirm LEDGER --all   或指定 ID；误判项用 reopen 重新分流\n")
    pri = {"BRAND": 0, "EDITORIAL": 1, "INTENT": 2, "OTHER": 3, "UNSORTED": 4, "UI": 5, "NOISE": 6}
    todo = [i for i in L["items"] if i["status"] in ("open", "conflict") and (not a.bucket or i["bucket"] == a.bucket)]
    todo.sort(key=lambda i: (pri.get(i["bucket"], 9), i["id"]))
    if not todo:
        print("无待处理片段。运行 blind 内部查漏，再 verify。"); return 0
    print(f"待处理 {len(todo)} 条，本批 {min(a.n, len(todo))} 条:\n")
    for i in todo[:a.n]:
        print(f"[{i['id']}] §{i['section']}  · 预分类 {i['bucket']}" + ("  · ⚠冲突" if i["status"] == "conflict" else ""))
        print(f"  原文: {i['text']}")
        print(f"  建议: {HINTS[i['bucket']]}")
        for q in QUESTIONS[i["bucket"]]: print(f"    ? {q}")
        print("  动作: place --ref | park --to product|editorial|ops | drop --why | split | conflict\n")
    return 0

def find(L, iid):
    for i in L["items"]:
        if i["id"] == iid: return i
    die(f"找不到片段 {iid}")

def cmd_confirm(a):
    L = load(a.ledger); n = 0
    for i in L["items"]:
        if i["status"] == "suggest-covered" and (a.all or i["id"] in a.ids):
            i["status"] = "covered"; n += 1
    save(a.ledger, L); print(f"已确认 {n} 条为已覆盖"); return 0

def cmd_reopen(a):
    L = load(a.ledger)
    for iid in a.ids:
        i = find(L, iid); i["status"] = "open"; i["refs"] = []
    save(a.ledger, L); print("已重新打开", ", ".join(a.ids)); return 0

def cmd_split(a):
    L = load(a.ledger); p = find(L, a.id)
    kids = []
    for n, t in enumerate(a.texts):
        kid = {"id": f"{p['id']}{chr(97 + n)}", "section": p["section"], "text": t, "bucket": classify(t),
               "status": "open", "refs": [], "note": f"拆自 {p['id']}"}
        kids.append(kid)
    p["status"] = "split"; p["note"] = "已拆为 " + ",".join(k["id"] for k in kids)
    L["items"].extend(kids); save(a.ledger, L)
    for k in kids: print(f"  [{k['id']}] {k['bucket']}: {k['text']}")
    return 0

def cmd_place(a):
    L = load(a.ledger); bp, d = brand_of(L, a.ledger); idx = ref_index(d)
    i = find(L, a.id); refs = [r.strip() for r in a.ref.split(",") if r.strip()]
    bad = [r for r in refs if r not in idx]
    if bad: die("以下 REF 在 brand.json 中不存在，请先写入再登记: " + ", ".join(bad))
    i["status"] = "placed"; i["refs"] = refs
    if a.text: i["cleaned"] = a.text
    save(a.ledger, L)
    layers = sorted({idx[r] for r in refs})
    print(f"[{i['id']}] → {', '.join(refs)}  ({'/'.join(layers)})")
    if {"L0", "L1"} & set(layers):
        print("  触及 L0/L1：核对人类决定，改动已签内容须按规模与阶段复签。")
    return 0

def pick(L, a):
    if a.bucket:
        return [i for i in L["items"] if i["status"] == "open" and i["bucket"] == a.bucket]
    return [find(L, x) for x in a.ids]

def cmd_park(a):
    L = load(a.ledger)
    if a.bucket == "UI" and not a.signals_checked:
        die("批量转存 UI 前须先完成信号检查（是否也在非界面物件中成立），确认后加 --signals-checked")
    its = pick(L, a)
    for i in its:
        i["status"] = "parked"; i["park_to"] = a.to
    save(a.ledger, L); print(f"已转存 {len(its)} 条 → downstream-{a.to}"); return 0

def cmd_drop(a):
    L = load(a.ledger); its = pick(L, a)
    for i in its:
        i["status"] = "dropped"; i["drop_why"] = a.why
    save(a.ledger, L)
    print(f"已丢弃 {len(its)} 条（{a.why}）:")
    for i in its[:8]: print("  -", i["text"][:60])
    if len(its) > 8: print(f"  …另 {len(its) - 8} 条")
    return 0

def cmd_conflict(a):
    L = load(a.ledger); i = find(L, a.id)
    i["status"] = "conflict"; i["note"] = f"与 {a.with_} 冲突: {a.note}"
    save(a.ledger, L); print("已标记冲突，交品牌方裁决（不由工具或代理裁决）"); return 0

DESIGN_AREAS = {"L0", "NAM", "LOGO", "COL", "TYP", "IMG", "VOI", "CMP", "MOT", "SND", "PUB", "DIG"}

def cmd_blind(a):
    L = load(a.ledger); bp, d = brand_of(L, a.ledger)
    scope = getattr(a, "scope", "design")
    def in_scope(b):
        if a.area: return b["area"] == a.area
        if scope == "design": return b["area"] in DESIGN_AREAS
        if scope == "governance": return b["area"] not in DESIGN_AREAS
        return True
    todo = [b for b in applicable_blindspots(d, L) if bs_state(L, b["id"]) == "open" and in_scope(b)]
    if not todo:
        if scope == "design" and not a.area:
            print("设计核心盲区已清零。如需继续核对治理/法务/无障碍/运营项，运行: blind LEDGER --scope governance")
        else:
            print("当前范围无待核项，运行 verify。")
        return 0
    print(f"[{scope}] 内部核对，非用户问卷。待核 {len(todo)} 条，本批 {min(a.n, len(todo))} 条:\n")
    for b in todo[:a.n]:
        print(f"[{b['id']}] ({b['area']}) {b['q']}")
        print(f"   核对理由: {b['why']}")
        print(f"   参考位置: {b['lands']}")
        print("   回应: answer --placed <已写入的REF> | --na <理由> | --defer <负责人>\n")
    return 0

def cmd_answer(a):
    L = load(a.ledger); bp, d = brand_of(L, a.ledger); idx = ref_index(d)
    ids = {b["id"] for b in load(CATALOG)["items"]}
    if a.bs not in ids: die("未知盲区 ID " + a.bs)
    if a.placed:
        refs = [r.strip() for r in a.placed.split(",")]
        bad = [r for r in refs if r not in idx]
        if bad: die("REF 不存在，请先写入 brand.json: " + ", ".join(bad))
        L["blindspots"][a.bs] = {"status": "answered", "refs": refs}
    elif a.na:
        L["blindspots"][a.bs] = {"status": "na", "note": a.na}
    elif a.defer:
        L["blindspots"][a.bs] = {"status": "deferred", "owner": a.defer}
    else:
        die("需要 --placed / --na / --defer 之一")
    save(a.ledger, L); print(a.bs, "→", L["blindspots"][a.bs]["status"]); return 0

def cmd_verify(a):
    L = load(a.ledger); bp, d = brand_of(L, a.ledger); idx = ref_index(d)
    errs, warns = [], []
    for i in L["items"]:
        if i["status"] == "placed":
            if not i["refs"]: errs.append(f"{i['id']}: placed 但缺少 REF")
            for r in i["refs"]:
                if r not in idx: errs.append(f"{i['id']}: REF {r} 不在 brand.json")
        if i["status"] == "parked" and i.get("park_to") not in ("product", "editorial", "ops"): errs.append(f"{i['id']}: parked 缺少去向")
    for k, v in L["blindspots"].items():
        for r in v.get("refs", []):
            if r not in idx: errs.append(f"{k}: REF {r} 不在 brand.json")
    openi = [i for i in L["items"] if i["status"] in OPEN_STATES]
    live = [b for b in applicable_blindspots(d, L) if bs_state(L, b["id"]) == "open"]
    for e in V.validate_brand(d, strict=False)["errors"]:
        errs.append("brand.json: " + e)
    placed = [i for i in L["items"] if i["status"] == "placed"]
    if placed and d.get("meta", {}).get("version") == L.get("core_version"):
        warns.append("已有归层内容但 brand.json 版本号未变，请升版本（minor/major）")
    if any(idx.get(r) in ("L0", "L1") for i in placed for r in i["refs"]):
        warns.append("有内容触及 L0/L1：改动已签内容须按规模与阶段复签")
    for m in errs: print("ERROR  ", m)
    for m in warns: print("WARN   ", m)
    print(f"未完成片段 {len(openi)} · 待核盲区 {len(live)} · 搁置盲区 {sum(1 for v in L['blindspots'].values() if v['status'] == 'deferred')}")
    ok = not errs and not openi and not live
    print("DONE" if ok else "NOT DONE")
    return 0 if ok else 1

def cmd_export(a):
    L = load(a.ledger); bp, d = brand_of(L, a.ledger); idx = ref_index(d)
    os.makedirs(a.output, exist_ok=True)
    for kind, title, note in (
        ("product", "产品设计系统待办（UI/UX，非品牌）", "品牌仅通过 `exports_to_product`（hard/advisory）单向供给，反向不回流。"),
        ("editorial", "编辑与出版手册待办（通用文体/排版/引注，非品牌）", "品牌仅通过 `exports_to_editorial` 与 L4 外部标准引用栈单向供给。"),
        ("ops", "组织/工程/法务/财务制度待办（非品牌）", "含 CoC/SECURITY.md/代码 LLM 政策/隐私档案/财务合规，与品牌仅留 3 条窄接口。"),
    ):
        rows = [i for i in L["items"] if i["status"] == "parked" and i.get("park_to") == kind]
        with open(os.path.join(a.output, f"downstream-{kind}.md"), "w", encoding="utf-8") as f:
            f.write(f"# {title}\n\n> 从品牌稿件剥离但仍有价值的内容。{note}\n\n")
            cur = None
            for i in sorted(rows, key=lambda x: (x["section"], x["id"])):
                if i["section"] != cur: cur = i["section"]; f.write(f"\n## {cur or '(无标题)'}\n")
                f.write(f"- {i.get('cleaned') or i['text']}  <sub>{i['id']}</sub>\n")
    c = Counter(i["status"] for i in L["items"])
    with open(os.path.join(a.output, "residue-report.md"), "w", encoding="utf-8") as f:
        f.write("# 余料分流报告\n\n")
        f.write("## 1. 统计\n" + "".join(f"- {k}: {v}\n" for k, v in c.items()))
        f.write("\n## 2. 归层映射\n")
        by = defaultdict(list)
        for i in L["items"]:
            if i["status"] == "placed":
                for r in i["refs"]: by[(idx.get(r, "?"), r)].append(i)
        for (lay, r), its in sorted(by.items()):
            f.write(f"- **{lay} · {r}** ← " + "; ".join(f"{i['id']} {i.get('cleaned') or i['text'][:30]}" for i in its) + "\n")
        f.write("\n## 3. 丢弃（按原因）\n")
        dc = defaultdict(list)
        for i in L["items"]:
            if i["status"] == "dropped": dc[i.get("drop_why", "other")].append(i)
        for k, v in dc.items():
            f.write(f"- {k}: {len(v)} 条，例:" + "；".join(x["text"][:24] for x in v[:3]) + "\n")
        f.write("\n## 4. 冲突（待品牌方裁决）\n")
        for i in L["items"]:
            if i["status"] == "conflict": f.write(f"- {i['id']} {i['text']} —— {i['note']}\n")
        f.write("\n## 5. 内部核对结果\n| ID | 域 | 问题 | 结果 |\n|---|---|---|---|\n")
        for b in applicable_blindspots(d, L):
            s = L["blindspots"].get(b["id"], {"status": "open"})
            res = {"answered": "已补入 " + ",".join(s.get("refs", [])), "na": "不适用:" + s.get("note", ""),
                   "deferred": "搁置，负责人 " + s.get("owner", ""), "open": "**未问**"}[s["status"]]
            f.write(f"| {b['id']} | {b['area']} | {b['q']} | {res} |\n")
    print("已输出到", a.output); return 0

# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    def add(name, fn, *args):
        p = sp.add_parser(name); p.set_defaults(fn=fn)
        for x in args: p.add_argument(*x[0], **x[1])
        return p
    A = lambda *n, **k: (n, k)
    add("gate", cmd_gate, A("brand"))
    add("init", cmd_init, A("brand"), A("input"), A("-o", "--output", required=True), A("--force", action="store_true"))
    add("status", cmd_status, A("ledger"))
    add("next", cmd_next, A("ledger"), A("-n", type=int, default=5), A("--bucket"))
    add("confirm", cmd_confirm, A("ledger"), A("ids", nargs="*"), A("--all", action="store_true"))
    add("reopen", cmd_reopen, A("ledger"), A("ids", nargs="+"))
    add("split", cmd_split, A("ledger"), A("id"), A("texts", nargs="+"))
    add("place", cmd_place, A("ledger"), A("id"), A("--ref", required=True), A("--text"))
    add("park", cmd_park, A("ledger"), A("ids", nargs="*"), A("--bucket"), A("--to", required=True, choices=["product", "editorial", "ops"]), A("--signals-checked", action="store_true"))
    add("drop", cmd_drop, A("ledger"), A("ids", nargs="*"), A("--bucket"), A("--why", required=True, choices=["noise", "dup", "history", "other"]))
    add("conflict", cmd_conflict, A("ledger"), A("id"), A("--with", dest="with_", required=True), A("--note", required=True))
    add("blind", cmd_blind, A("ledger"), A("-n", type=int, default=5), A("--area"), A("--scope", default="design", choices=["design", "governance", "all"]))
    p = add("answer", cmd_answer, A("ledger"), A("bs"), A("--placed"), A("--na"), A("--defer"))
    add("verify", cmd_verify, A("ledger"))
    add("export", cmd_export, A("ledger"), A("-o", "--output", required=True))
    a = ap.parse_args()
    sys.exit(a.fn(a) or 0)

if __name__ == "__main__":
    main()
