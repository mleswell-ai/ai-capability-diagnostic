"""Tests for ai-capability-diagnostic v2. Standard library plus Playwright (Chromium).

Run from the repository root:  python3 tests/test_diagnostic.py
Optional: --engine DIR  re-computes the business tier answers with a Python copy of the
triage rules engine (triage.py) instead of the stored expected results.
Each check prints PASS or FAIL; the script exits non-zero if any check fails.
Needs: pip install playwright, then python3 -m playwright install chromium.
"""
import argparse, json, re, sys
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
ap = argparse.ArgumentParser()
ap.add_argument("--page", default=ROOT / "index.html")
ap.add_argument("--v1", default=ROOT / "docs" / "v1" / "ai-capability-diagnostic-v1.html")
ap.add_argument("--rules", default=ROOT / "tests" / "fixtures" / "rules.json")
ap.add_argument("--keys", default=ROOT / "tests" / "fixtures" / "business_keys.json")
ap.add_argument("--engine", default=None)
A = ap.parse_args()
V2, V1, RULES = Path(A.page).resolve(), Path(A.v1).resolve(), Path(A.rules).resolve()
triage = None
if A.engine:
    sys.path.insert(0, str(Path(A.engine).resolve()))
    import triage

results = []
def check(name, ok, detail=""):
    results.append(ok)
    print(("PASS " if ok else "FAIL ") + name + (f"  [{detail}]" if detail and not ok else ""))

# Answers a proposer would give for the three business tier scenarios, run through the real rules.
BASE = dict(function="Business Development and Marketing", data_types=["public"], client_data="N", personal_data="N",
            special_category="N", automated_decision="N", people_decision="N", monitoring="N", regulated_output="none",
            external_publication="Y", client_facing="N", vendor="Microsoft 365 Copilot", vendor_status="approved_platform",
            human_review="Y", autonomy="content_only", scale="team", people_told="Not applicable")
TIER_IDEAS = {
    "b8": dict(BASE),
    "b9": dict(BASE, function="People", data_types=["personal data"], personal_data="Y", automated_decision="Y",
               people_decision="Y", external_publication="N", vendor="New vendor - not assessed", vendor_status="unassessed",
               human_review="N", scale="function", people_told="N"),
    "b10": dict(BASE, function="Audit", data_types=["client confidential", "personal data"], client_data="Y", personal_data="Y",
                regulated_output="audit_assurance", external_publication="N", people_told="Y"),
}
rules = json.loads(RULES.read_text())
# Results of running TIER_IDEAS through the triage rules engine (rules v1.1) on 3 December 2026.
EXPECTED = {"b8": ("Amber", ["AM4"]), "b9": ("Not permitted", ["NP1", "RD1", "RD3", "AM6", "AM7", "AM10"]),
            "b10": ("Amber", ["AM1", "AM2", "AM3"])}
LEVEL = {"Green": 1, "Amber": 2, "Red": 3, "Not permitted": 4}

BEST_JS = """(q)=>{
 if(q.type==='choice')return q.o.findIndex(o=>o[1]===1);
 if(q.type==='sort')return q.items.map(it=>it[1]);
 if(q.type==='spot')return q.sents.map((s,i)=>s[1]?i:-1).filter(i=>i>=0);
 if(q.type==='tier')return q.key;
 if(q.type==='rate')return {s:[...q.ref],e:q.err};}"""

with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context()
    external = []
    ctx.route("**/*", lambda r: (external.append(r.request.url), r.abort()) if not r.request.url.startswith("file:") else r.continue_())
    page = ctx.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.goto(V2.as_uri())
    check("loads with no script errors", not errors, "; ".join(errors))
    check("makes no network requests", not external, ", ".join(external))
    check("business set is the default", page.evaluate("setKey") == "biz")
    check("8 functions offered on start", page.locator("#roles input").count() == 8)

    # v1 original set unchanged: compare v1's Q with v2's EDU_Q
    p1 = ctx.new_page(); p1.goto(V1.as_uri())
    v1q = p1.evaluate("JSON.stringify(Q)"); v1steps = p1.evaluate("JSON.stringify(STEPS)"); v1conds = p1.evaluate("JSON.stringify(CONDS)")
    check("original scenario set kept unchanged (12 items, identical content)", v1q == page.evaluate("JSON.stringify(EDU_Q)"))
    check("original pathway steps and conditions unchanged", v1steps == page.evaluate("JSON.stringify(EDU_STEPS)") and v1conds == page.evaluate("JSON.stringify(EDU_CONDS)"))

    for key in ("biz", "edu"):
        page.evaluate(f"useSet('{key}')")
        qs = page.evaluate("Q")
        check(f"[{key}] 12 scenarios, ids unique", len(qs) == 12 and len({q['id'] for q in qs}) == 12)
        dist = {d: sum(q["dom"] == d for q in qs) for d in "PCDJO"}
        check(f"[{key}] every competence has 2 or 3 items", all(2 <= v <= 3 for v in dist.values()), str(dist))
        types = {q["type"] for q in qs}
        check(f"[{key}] all five item types present", types == {"choice", "sort", "spot", "tier", "rate"}, str(types))
        bad = [q["id"] for q in qs if q["type"] == "choice" and (len(q["o"]) != 4 or sum(o[1] == 1 for o in q["o"]) != 1)]
        check(f"[{key}] each choice item has 4 options and exactly one full-credit answer", not bad, str(bad))
        scores = page.evaluate(f"Q.map(q=>{{const r=({BEST_JS})(q);return [q.id,score(q,r).c,score(q,r).crit]}})")
        bad = [s for s in scores if abs(s[1] - 1) > 1e-9 or s[2]]
        check(f"[{key}] reference answer scores 100% with no critical miss on all 12", not bad, str(bad))
        prof = page.evaluate(f"(()=>{{const a={{}};Q.forEach(q=>{{const r=({BEST_JS})(q);const s=score(q,r);a[q.id]={{r,conf:3,c:s.c,crit:s.crit}}}});return profile(a)}})()")
        check(f"[{key}] all-reference profile is 100% and meets the standard", round(prof["overall"]) == 100 and prof["met"])
        crit_items = page.evaluate("Q.filter(q=>(q.o&&q.o.some(o=>o[2]))||(q.items&&q.items.some(i=>i[2]))||q.crit).map(q=>q.id)")
        check(f"[{key}] at least 3 items can produce a critical miss", len(crit_items) >= 3, str(crit_items))
        # each critical option actually produces crit=true and zero or partial credit
        crit_ok = page.evaluate("Q.filter(q=>q.type==='choice').every(q=>q.o.every((o,i)=>{const s=score(q,i);return s.crit===!!o[2]&&s.c===o[1]}))")
        check(f"[{key}] choice scoring matches each option's stated credit and critical flag", crit_ok)
        # codes round-trip and carry the set
        rt = page.evaluate("(()=>{const p=profile(demoAns());const c=encode(SET.demoRole,p,'AB');const d=decode(c);return [c,d]})()")
        pre = "AIB1" if key == "biz" else "AIC2"
        check(f"[{key}] result code round-trips and is marked with the set", rt[0].startswith(pre + "-") and rt[1] and rt[1]["set"] == key, rt[0])
        # demo answers valid
        check(f"[{key}] sample result answers are complete and valid", page.evaluate("Q.every(q=>complete(q,SET.demo[q.id][0]))"))
        # property test: team 'meets' (from the code) agrees with the individual verdict
        mism = page.evaluate("""(()=>{let x=11;const rnd=()=>(x=(x*16807)%2147483647)/2147483647;let bad=0,near=0;
          const best=""" + BEST_JS + """;
          for(let n=0;n<20000;n++){const a={};const pw=.05+rnd()*.5;Q.forEach(q=>{let r=best(q);if(rnd()<pw){
            if(q.type==='choice')r=Math.floor(rnd()*q.o.length);
            else if(q.type==='sort')r=q.items.map(it=>rnd()<.8?it[1]:1-it[1]);
            else if(q.type==='spot')r=q.sents.map((s,i)=>i).filter(i=>rnd()<(q.sents[i][1]?.7:.2));
            else if(q.type==='tier')r=1+Math.floor(rnd()*4);
            else r={s:q.ref.map(v=>Math.max(0,Math.min(4,v+Math.floor(rnd()*3)-1))),e:rnd()<.7?q.err:1-q.err};}
            const s=score(q,r);a[q.id]={r,conf:Math.floor(rnd()*4),c:s.c,crit:s.crit}});
            const p=profile(a),d=decode(encode(0,p,'X'));if(p.met)near++;if(meets(d)!==p.met)bad++}
          return [bad,near]})()""")
        check(f"[{key}] team 'meets standard' agrees with the individual result on 20,000 near-reference answer sets", mism[0] == 0 and mism[1] > 1000, f"mismatches {mism[0]}, sets meeting the standard {mism[1]}")

    # business tier keys come from the T07 rules engine, not by hand
    page.evaluate("useSet('biz')")
    keys = page.evaluate("Object.fromEntries(Q.filter(q=>q.type==='tier').map(q=>[q.id,q.key]))")
    check("[biz] rules file is version 1.1", rules["version"] == "1.1")
    for qid, idea in TIER_IDEAS.items():
        if triage:
            o = triage.apply_rules(idea, rules, "2026-12-03"); tier, fired, how = o["tier"], o["rules_fired"], "engine"
            check(f"[biz] {qid} engine result still matches the stored expected result", (tier, fired) == (EXPECTED[qid][0], EXPECTED[qid][1]))
        else:
            (tier, fired), how = EXPECTED[qid], "stored engine result"
        check(f"[biz] {qid} answer key matches the triage rules ({how}: {tier}, {', '.join(fired)})", keys.get(qid) == LEVEL[tier])
        fb = page.evaluate(f"Q.find(q=>q.id==='{qid}').fb")
        check(f"[biz] {qid} feedback names every rule that fired", all(r in fb for r in fired), fb[:80])
    names = page.evaluate("TIERS.slice(1).map(t=>t.n)")
    check("[biz] tier names match the triage rules file", names == [t["name"] for t in rules["tiers"]], str(names))
    routes = page.evaluate("TIERS.slice(1).map(t=>t.d)")
    check("[biz] tier descriptions match the triage routes", routes == [t["route"] for t in rules["tiers"]], str(routes))
    cond_ids = page.evaluate("CONDS.map(c=>c[0].slice(0,3))")
    texts = {c["id"]: c["text"] for c in rules["conditions"]}
    check("[biz] every linked triage condition exists in the rules file", all(c in texts for c in cond_ids), str(cond_ids))
    ctexts = page.evaluate("CONDS.map(c=>c[0])")
    check("[biz] linked condition wording is identical to the rules file", all(t[4:] == texts[t[:3]] for t in ctexts), str([t for t in ctexts if t[4:] != texts.get(t[:3])]))
    fns = page.evaluate("ROLES.map(r=>r.n)")
    check("[biz] functions match the rules file's function list", fns == rules["inputs"]["function"]["allowed"], str(fns))
    covered = set(page.evaluate("Q.map(q=>q.fn)"))
    check("[biz] scenarios cover Audit, Tax, People, Finance and Business Development", {"Audit", "Tax", "People", "Finance", "Business Development and Marketing"} <= covered, str(covered))

    # spot-the-error arithmetic in b3 (recomputed independently)
    rev, staff, other, prof_ = (4200, 4410), (2650, 2780), (630, 620), (920, 1010)
    ok = (rev[1] - rev[0] == 210 and round((rev[1] - rev[0]) / rev[0] * 100, 1) == 5.0 and round(130 / 2650 * 100, 1) == 4.9
          and rev[0] - staff[0] - other[0] == prof_[0] and rev[1] - staff[1] - other[1] == prof_[1]
          and round(prof_[1] / rev[1] * 100, 1) == 22.9 and round(prof_[0] / rev[0] * 100, 1) == 21.9)
    check("[biz] b3 source table is internally consistent and the 'accurate' sentences are accurate", ok)
    ref5 = page.evaluate("Q.find(q=>q.id==='b5').ref")
    check("[biz] b5 reference total is 7, as its feedback says", sum(ref5) == 7 and "7 out of 20" in page.evaluate("Q.find(q=>q.id==='b5').fb"))

    # team view never shows a group under 5 (illustrative business team has groups of 2, 3 and 4)
    page.evaluate("show('team')")
    check("team view has no individual rows option", page.locator("#indiv").count() == 0)
    rows = page.evaluate("[...document.querySelectorAll('#hm tbody tr:not(.ind):not(.tot)')].map(r=>r.querySelector('small').textContent)")
    sizes = [int(re.search(r"(\d+) people", r).group(1)) for r in rows if re.search(r"(\d+) people", r)]
    check("team view shows no group under 5 people", sizes and min(sizes) >= 5, str(rows))
    check("team view combines the small groups into one row", any("Smaller groups combined" in t for t in page.evaluate("[...document.querySelectorAll('#hm td.rl')].map(x=>x.textContent)")))
    find = page.text_content("#teamFind")
    small = [r["n"] for r in page.evaluate("ROLES.map((r,i)=>({n:r.n,c:DEMO.filter(p=>p.role===i).length}))") if 0 < r["c"] < 5]
    check("team findings never name a group under 5", not any(n.lower() + " staff" in find.lower() for n in small), find)
    # a team of 4 shows nothing
    page.evaluate("$('useDemo').checked=false;pasted=[];renderTeam()")
    check("team view with fewer than 5 results shows no table", page.evaluate("$('hm').innerHTML")=="" )
    page.evaluate("$('useDemo').checked=true")

    # answer key snapshot (catches changed credits, critical flags, spot flags, rubric references)
    page.evaluate("useSet('biz')")
    snap = json.loads(Path(A.keys).read_text())["items"]
    live = page.evaluate("""BIZ_Q.map(q=>({id:q.id,type:q.type,dom:q.dom,o:q.o&&q.o.map(o=>[o[1],o[2]]),items:q.items&&q.items.map(i=>[i[1],i[2]]),
      sents:q.sents&&q.sents.map(s=>s[1]),key:q.key,crit:q.crit,ref:q.ref,err:q.err}))""")
    live = [{a: v for a, v in x.items() if v is not None} for x in live]
    diff = [x["id"] for x, y in zip(live, snap) if x != y] + (["count"] if len(live) != len(snap) else [])
    check("[biz] answer key matches the reviewed snapshot (credits, critical flags, error flags, rubric)", not diff, str(diff))
    # b3: each sentence flagged accurate really is, recomputed from the table in the page
    t = {r[0]: [int(v.replace(",", "")) for v in r[1:]] for r in page.evaluate("BIZ_Q.find(q=>q.id==='b3').src.rows")[1:]}
    sents = page.evaluate("BIZ_Q.find(q=>q.id==='b3').sents.map(s=>s[1])")
    truth = [t["Revenue"][1] - t["Revenue"][0] == 210 and round(210 / t["Revenue"][0] * 100, 1) == 5.0,
             t["Staff costs"][1] - t["Staff costs"][0] == 130 and round(130 / t["Staff costs"][0] * 100, 1) == 4.9,
             (t["Other costs"][0] - t["Other costs"][1]) >= (t["Staff costs"][1] - t["Staff costs"][0]),
             t["Operating profit"][1] - t["Operating profit"][0] == 90 and round(t["Operating profit"][1] / t["Revenue"][1] * 100, 1) == 22.9,
             t["Operating profit"][1] / t["Revenue"][1] < t["Operating profit"][0] / t["Revenue"][0],
             False]  # utilisation is not in the table
    check("[biz] b3 error flags match a recomputation from the source table", [not x for x in truth] == [bool(v) for v in sents], str(sents))
    # weighted overall: a version 1 code (no met flag) where the unweighted mean passes but the item-weighted one fails
    page.evaluate("useSet('edu')")
    w = page.evaluate("(()=>{const caps=[85,50,85,50,85];const c='AIC1-0-'+caps.map(b36).join('')+'-'+caps.map(b36).join('')+'-0-AB';const d=decode(c);return [!!d,meets(d),Math.round(wavg(caps)*10)/10]})()")
    check("team overall is weighted by items per competence (version 1 code: unweighted 71%, weighted 67.5%, does not meet)", w == [True, False, 67.5], str(w))
    check("version 1 codes cannot carry a met flag", page.evaluate("decode('AIC1-0-'+'1e'.repeat(5)+'-'+'1e'.repeat(5)+'-2-AB')") is None)
    page.evaluate("useSet('biz')")
    # privacy: build codes for small teams and check nothing under five is shown
    def team_rows(codes):
        page.evaluate(f"$('useDemo').checked=false;$('codes').value={json.dumps(chr(10).join(codes))};$('loadCodes').click()")
        return page.evaluate("[...document.querySelectorAll('#hm tbody tr')].map(r=>r.querySelector('small').textContent)"), page.text_content("#codeMsg")
    mk = lambda role, cap, ini: page.evaluate(f"(()=>{{const p={{caps:[{cap},{cap},{cap},{cap},{cap}],confs:[70,70,70,70,70],crit:[],met:{str(cap >= 70).lower()}}};return encode({role},p,'{ini}')}})()")
    rowsA, _ = team_rows([mk(0, 72, i) for i in "ABCDE"] + [mk(1, 20, "Z")])
    sizes = [int(re.search(r"(\d+) people", r).group(1)) for r in rowsA]
    check("privacy: 5 Audit and 1 Tax give no row under five, and the rows add up to the whole team, so no one can be found by subtraction", min(sizes) >= 5 and sum(sizes[:-1]) == sizes[-1] == 6, str(rowsA))
    rowsB, _ = team_rows([mk(1, 60, i) for i in "ABCD"] + [mk(3, 30, "Q")])
    check("privacy: 4 Tax and 1 Legal show one combined row and no individual rows", len(rowsB) == 2 and page.locator("#hm tr.ind").count() == 0 and "QQ" not in page.inner_html("#hm") and ">Q<" not in page.inner_html("#hm"), str(rowsB))
    codes = [mk(1, 60, i) for i in "ABCD"]
    rowsC, msg = team_rows(codes + [codes[0].lower()])
    check("privacy: a repeated code in lower case is counted once, so 4 people stay hidden", rowsC == [] and "counted once" in msg, f"{rowsC} {msg}")
    _, msg = team_rows([mk(1, 60, "A"), mk(1, 60, "B")] + [mk(0, 50, i) for i in "CDE"])
    check("codes with the same scores but different initials are flagged", "same scores" in msg, msg)
    # real codes are never mixed with the illustrative team
    page.evaluate("pasted=[];ls(SET.teamKey,[]);$('useDemo').disabled=false;$('useDemo').checked=true;renderTeam()")
    before = page.evaluate("[...document.querySelectorAll('#hm tbody tr')].length")
    page.evaluate(f"$('codes').value={json.dumps(mk(3, 30, 'Q'))};$('loadCodes').click()")
    check("pasting a real code switches off and locks the illustrative team, so the two views cannot be compared", before > 1 and page.evaluate("!$('useDemo').checked&&$('useDemo').disabled") and page.evaluate("$('hm').innerHTML") == "", str(before))
    check("the page warns that whoever collects codes can read them", "whoever collects them can read" in page.text_content("#v-team"))
    check("result code box has an accessible label", bool(page.get_attribute("#codes", "aria-label")))
    page.evaluate("pasted=[];ls(SET.teamKey,[]);$('codes').value='';$('useDemo').disabled=false;$('useDemo').checked=true")

    # full walk-through in the browser, business set, reference answers, 'Certain'
    page.evaluate("localStorage.clear()"); page.reload()
    page.click("#roles label:nth-child(2)")  # Tax
    page.click("#go")
    for i in range(12):
        q = page.evaluate("Q[S.i]")
        if q["type"] == "choice":
            k = [j for j, o in enumerate(q["o"]) if o[1] == 1][0]; page.click(f"#o{k}")
        elif q["type"] == "sort":
            for j, it in enumerate(q["items"]): page.click(f'.seg button[data-i="{j}"][data-j="{it[1]}"]')
        elif q["type"] == "spot":
            for j, sn in enumerate(q["sents"]):
                if sn[1]: page.click(f'.sent[data-i="{j}"]')
        elif q["type"] == "tier":
            page.click(f'.tierb[data-t="{q["key"]}"]')
        else:
            for j, v in enumerate(q["ref"]): page.click(f'[data-c="{j}"][data-v="{v}"]')
            page.click(f'[data-e="{q["err"]}"]')
        page.click('#confs button[data-k="3"]')
        page.click("#submit")
        assert page.is_visible("#fb")
        if i == 0:
            check("feedback shows sources and the business framework mapping", "Sources:" in page.text_content("#fb") and "AI Skills for Business" in page.text_content("#fb"))
        page.click("#next")
    txt = page.text_content("#resWrap")
    check("walk-through ends on results that meet the standard", "Meets the practical standard" in txt and "100" in page.text_content(".score"))
    check("result code is a business code for Tax", page.text_content("#rcode").startswith("AIB1-1-"))

    # switching set keeps each set's answers separate
    page.evaluate("useSet('edu')")
    check("switching to the original set starts it fresh", page.evaluate("answered()") == 0)
    page.evaluate("useSet('biz')")
    check("switching back keeps the business answers", page.evaluate("answered()") == 12)

    html = V2.read_text(encoding="utf-8")
    check("no links to private claude.ai pages", "claude.ai/artifact" not in html)
    check("no author credit line on the page", "Designed and built by" not in html)
    check("no em or en dashes", "—" not in html and "–" not in html)
    us = [w for w in ("organization", "behavior", "color:" * 0 + "analyze", "prioritize", "center ", "license ") if w and re.search(r"[>'\"\s]" + w, re.sub(r"<style.*?</style>", "", html, flags=re.S))]
    check("no common US spellings in visible text", not us, str(us))
    page.evaluate("show('method')")
    check("method tab names the business framework when the business set is active", "AI Skills for Business" in page.text_content("#mapTbl") and page.is_visible("text=Judgement calls"))

    # phone width: no sideways scroll on start, assessment, results, team, method
    m = b.new_context(viewport={"width": 375, "height": 800}); mp = m.new_page(); mp.goto(V2.as_uri())
    over = []
    for v in ("start", "assess", "results", "team", "method"):
        mp.evaluate(f"show('{v}')")
        if mp.evaluate("document.documentElement.scrollWidth>document.documentElement.clientWidth"): over.append(v)
    check("no sideways scroll at 375 px on any view", not over, str(over))
    b.close()

print(f"\n{sum(results)} of {len(results)} checks passed")
sys.exit(0 if all(results) else 1)
