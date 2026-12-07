"""keel-cloud 339 / keel-web 337 (the price card as a wizard) and keel-cloud 338 (the sign-off read before it is asked),
checked on a live Keel with the real model (`PROFILE=remote`: the staging twin): `make e2e-339 PROFILE=remote`.

THREE money studies of the Transload story (`told_scenarios.FOUNDER_BEATS`, the one e2e-182 tells), each under its own
founder on Keel's door (`@keel-backtest.test`, outside `fake-for`: Keel's AI reads every story; a founder's 2,000
credits buy one lock, so one study a founder; a money study's parent must be the founder's own, so each founder makes
the whole chain): the problem told on the wire and agreed, its film built, its window stored; then (keel-cloud 340,
spec 182 FR-9: a money study names an agreed solution project, the name-only start is gone) a SOLUTION project on the
problem (`POST /v2/projects` SOLUTION, `parentProjectId` the problem), its idea told in the entry's own words
(`story_screens.IdeaWire`, `film_frames.entry_idea_beats`: the stamp, the brand, the four beats) and agreed (`POST
idea/confirm`) -- nothing more on it (its build not waited for, no pilot, no lock); then the money study on the solution
(`POST /v2/projects` COMMERCIAL, `parentProjectId` the solution, lineage naming both), the idea's name it serves read
(`GET idea`), the persona (someone else decides: the operations director), the money questions written, and the
commercial step walked on the wire as keel-web sends it:

- the cost card (spec 330): `GET calibration/COMMERCIAL/existing-sacrifice` read, the cost saved as money, about $3,000
  a month per terminal (the story says the cost in words only);
- **the price wizard (339)**: `GET calibration/COMMERCIAL/price` (the first step), then `POST` with every answer held on
  each Continue, each POST timed, every served step kept (part, question, choices, picked, note), until the finish;
  saved with `PUT calibration/COMMERCIAL` (`answers: [finish.answer]`); `GET price` again opens at the finish;
- Buyer and payer (`PUT calibration/COMMERCIAL/buyer-payer`, the roles read: *the terminal manager would have to agree
  too*), Purchase friction (`GET purchase-steps`, the first step picked, *a month*);
- the lock on the wire (`POST lock`), then `GET overview` read every second until the questions leave WRITING
  (**338 FR-4**: the sign-off check holds them) -- the wait timed;
- the stored questions read as a stranger hears them: the founder's dry run of the decision-maker's kind
  (`GET interviewer/try/{roleId}`, nothing stored) and the plan's written items -- the sign-off (Buyer and payer), the
  price question and *can they afford it* -- the sign-off compared with code's composed form (`price_wizard
  .composed_sign_off` with the idea's served name: word for word = composed, else a correction the check made) and
  held to 338's spoken rules;
- the Overview's price line: `DimensionStanding.priceWords` on `GET standings` is the finish's sentence (339 FR-9; the
  web draws *Your price: {priceWords}*).

The studies: (i) a regular fee, $1,000 a month per terminal, $10,000 up front -- never asked the comparing number;
(ii) $40 a month per *camera* (the founder's own unit) -- the comparing number asked, $800, nothing up front; (iii) one
price paid once, $12,000 per terminal.

**It spends money** (Keel's own AI on the twin: three stories read, three problem films' pictures, three ideas read and
their films built (confirm starts the build; nothing waits for it), three solution calibrations, the money questions,
three cost readings, three roles readings, three purchase-step readings, three sign-off checks) and writes three
founders, three problem projects, three solution projects (agreed, never locked) and three locked money studies; it
deletes nothing and answers no link. Never in `make eval`, `make unit`, the matrix or a schedule (not a `test_*.py`).

Writes `runs/339/<stamp>/report.md` and `walk.json`.
"""

from __future__ import annotations

import json
import time

import pytest

from evals import price_wizard as pw
from evals import told_scenarios as tsc
from evals.e2e_182_told_scenarios import BUILD_WAIT_S, PAID_DOMAIN, PROJECT_PRICE, _entry, tell_by_next
from harness import film_frames as ff
from harness import film_strangers as fs
from harness import story_screens as ss
from harness.browser import Auth
from harness.evidence import RUNS_DIR, _git_info, write_versions
from harness.steps import Recorder
from stack import remote
from stack.config import REPO_ROOT

pytestmark = pytest.mark.live

CALIBRATION_WAIT_S = 180
QUESTIONS_WAIT_S = 300
TRY_WAIT_S = 300
PRICE = "commercial.price"
ABILITY = "commercial.ability_to_pay"
BUYER_PAYER = "commercial.buyer_payer_alignment"
FRICTION = "commercial.purchase_friction"
COST = "commercial.existing_sacrifice"


class Walk:
    """One study's founder on the wire: every call timed and kept."""

    def __init__(self, run, project_id: str):
        self.run = run
        self.base = f"/v2/projects/{project_id}"
        self.calls: list[dict] = []

    def call(self, method: str, path: str, body: dict | None = None) -> tuple[int, object, float]:
        started = time.monotonic()
        status, answer = self.run.call(method, f"{self.base}{path}", body)
        secs = round(time.monotonic() - started, 2)
        self.calls.append({"method": method, "path": path, "status": status, "secs": secs, "sent": body,
                           "body": answer})
        return status, answer, secs

    def get(self, path: str) -> dict:
        status, body, _ = self.call("GET", path)
        return body if status < 400 and isinstance(body, dict) else {}

    def revision(self) -> int | None:
        return self.get("/calibration/COMMERCIAL").get("revision")


def wait_for(read, done, *, timeout_s: float, every_s: float = 1.0):
    started = time.monotonic()
    value = read()
    while not done(value) and time.monotonic() - started < timeout_s:
        time.sleep(every_s)
        value = read()
    return value, round(time.monotonic() - started, 1)


def question(view: dict, dimension: str) -> dict:
    return next((q for q in view.get("questions") or [] if q.get("dimension") == dimension), {})


def walk_the_wizard(w: Walk, study: pw.Study, out: dict) -> dict | None:
    """339 FR-1 to FR-6 on the wire: GET the first step, then POST every answer held on each Continue until the finish.
    Returns the last view."""
    status, view, secs = w.call("GET", "/calibration/COMMERCIAL/price")
    out["get_first"] = {"status": status, "secs": secs,
                        "steps": [pw.step_row(s) for s in (view or {}).get("steps") or []] if isinstance(view, dict)
                        else view}
    if status != 200 or not isinstance(view, dict):
        out["faults"].append({"kind": "product", "what": f"GET price {status}", "body": view})
        return None
    posts: list[dict] = []
    for _ in range(12):
        steps = view.get("steps") or []
        held = pw.held_after(study, steps)
        missing = pw.unanswered(steps, held)
        if missing:
            out["faults"].append({"kind": "harness", "what": f"no answer for {missing} in the plan"})
            return view
        if view.get("finish") and len(held) >= len(steps):
            break
        status, view, secs = w.call("POST", "/calibration/COMMERCIAL/price", held)
        served = (view or {}).get("steps") or [] if isinstance(view, dict) else []
        posts.append({"sent": held, "status": status, "secs": secs,
                      "served": pw.step_row(served[-1]) if served else None,
                      "finish": (view or {}).get("finish") is not None if isinstance(view, dict) else None})
        if status != 200 or not isinstance(view, dict):
            out["faults"].append({"kind": "product", "what": f"POST price {status}", "sent": held, "body": view})
            out["posts"] = posts
            return None
    out["posts"] = posts
    out["steps"] = [pw.step_row(s) for s in view.get("steps") or []]
    out["finish"] = {k: (view.get("finish") or {}).get(k) for k in ("sentence", "typical", "typicalNote")}
    out["finish_answer"] = (view.get("finish") or {}).get("answer")
    out["currency"] = view.get("currency")
    return view


def judge_the_wizard(study: pw.Study, out: dict) -> None:
    faults = out["faults"]
    parts = tuple(s["part"] for s in out.get("steps") or [])
    if parts != study.parts:
        faults.append({"kind": "product", "what": "the steps served", "served": parts, "want": study.parts})
    typical = pw.typical_steps(out.get("steps") or [])
    if study.typical_owed and not typical:
        faults.append({"kind": "product", "what": "the comparing number (TYPICAL) was owed and not asked (339 FR-3)"})
    if not study.typical_owed and typical:
        faults.append({"kind": "product", "what": "the comparing number was asked where 339 FR-3 says never",
                       "question": typical[0].get("question")})
    faults.extend({"kind": "product", **f} for f in pw.range_faults(out.get("steps") or [], out.get("finish")))
    faults.extend({"kind": "product", **f} for f in pw.stored_low_equals_high(out.get("finish_answer")))
    sentence = (out.get("finish") or {}).get("sentence")
    if sentence != study.finish:
        faults.append({"kind": "product", "what": "the finish sentence", "served": sentence, "want": study.finish})
    unit = next((s for s in out.get("steps") or [] if s["part"] == "UNIT"), None)
    if unit and not study.own_unit and unit.get("picked") != pw.COST_UNIT:
        faults.append({"kind": "product", "what": "the cost's unit is not picked on UNIT (339 FR-2)",
                       "picked": unit.get("picked"), "choices": unit.get("choices")})
    period = next((s for s in out.get("steps") or [] if s["part"] == "PERIOD"), None)
    if period and period.get("picked") != pw.COST["period"]:
        faults.append({"kind": "product", "what": "the cost's period is not picked on PERIOD (339 FR-2)",
                       "picked": period.get("picked")})


def agree_a_solution(run, entry: dict, story: dict, problem: str, name: str) -> dict:
    """keel-cloud 340 FR-1 (261 FR-1): the solution project a money study names, made the cheapest way the cloud allows
    -- `POST /v2/projects` SOLUTION on the problem, its idea told in the entry's own words (`film_frames
    .entry_idea_beats`, as run_film's and e2e-177's solutions are) through `story_screens.IdeaWire` (the stamp, the
    brand, the four beats), then the board's yes (`POST idea/confirm`), which is all `requireSolutionParent` reads. Its
    build (started by the yes) is not waited for; no pilot, no calibration, no lock. A refused step stops the study."""
    status, created = run.call("POST", "/v2/projects", pw.solution_create(name, problem))
    lineage = (created or {}).get("lineage") if isinstance(created, dict) else None
    assert status == 201 and isinstance(created, dict), ("the solution on the problem", status, created)
    faults = pw.lineage_faults(lineage, problem=problem)
    assert not faults, ("the solution's lineage", faults)
    solution = str(created["projectId"])
    wire = ss.IdeaWire(run.call, solution)
    composed = ff.entry_idea_beats(entry, story)
    brand = composed["brand"]
    out: dict = {"id": solution, "create": status, "lineage": lineage, "brand": brand, "calls": wire.writes}
    stamped = wire.stamp()
    branded = wire.brand(name=brand["name"], colour=brand.get("colour"), tagline=brand.get("tagline"))
    assert (branded.get("status") or 500) < 300, ("the brand refused", branded.get("status"), branded.get("body"))
    told = wire.tell(list(composed["beats"]), {n: list(w) for n, w in composed["then"].items()})
    confirmed = wire.confirm()
    out.update({"stamp": stamped.get("status"), "beats": [{"turn": b["turn"], "next": b.get("next"),
                                                           "answers": len(b.get("answers") or [])} for b in told],
                "confirm": confirmed.get("status")})
    assert confirmed.get("status") == 200, ("idea/confirm", confirmed.get("status"), confirmed.get("body"))
    return out


def one_study(stack, browser, study: pw.Study, short: str, bundle) -> dict:
    out: dict = {"study": study.key, "what": study.what, "faults": []}
    recorder = Recorder(bundle / study.key)
    context = browser.new_context()
    w = None
    try:
        page = context.new_page()
        page.set_default_navigation_timeout(90_000)
        ident = f"price-339-{study.key}-{short}"
        founder = remote.register_cell_identity(
            stack, f"e2e-339 · price wizard · {study.key} · {time.strftime('%Y-%m-%d', time.gmtime())}",
            name=f"Price Founder {short}", id=ident, email=f"{ident}@{PAID_DOMAIN}")
        out["founder"] = founder.id
        Auth(page, recorder, stack.web_base_url).sign_up(founder)
        run = fs.FilmRun(stack=stack, browser=browser, recorder=recorder, context=context, page=page, stamp=short)
        me = run.get("/v2/me") or {}
        out["me"] = {k: me.get(k) for k in ("aiPath", "creditsAvailable")}
        if me.get("aiPath") != "KEEL":
            out["faults"].append({"kind": "harness", "what": "not on Keel's door", "me": out["me"]})
            return out
        # the problem: told, agreed, built
        status, created = run.call("POST", "/v2/projects", {"name": f"339 transload {study.key} {short}",
                                                            "scope": "PROBLEM", "market": {"country": "US"}})
        assert status < 300 and isinstance(created, dict), (status, created)
        problem = created["projectId"]
        out["problem"] = problem
        wire = ss.StoryWire(run.call, problem)
        tell_by_next(wire)
        confirmed = wire.confirm()
        assert confirmed.get("status") == 200, ("story/confirm", confirmed.get("status"), confirmed.get("body"))
        started = time.monotonic()
        story = ff.wait_built(wire.story, timeout_s=BUILD_WAIT_S)
        out["build"] = {"state": (story.get("build") or {}).get("state"), "secs": round(time.monotonic() - started)}
        # the problem's window, as its window screen stores it (keel-web 314 FR-2 reads it before a study is made on it;
        # the solution's confirm writes its context in this stored window)
        entry = _entry(stack)
        status, _ = run.call("PUT", f"/v2/projects/{problem}/context/window",
                             {"recallWindow": fs.recall_window(entry)})
        out["problem_window"] = status
        # keel-cloud 340: the money study names an agreed solution project -- the solution first, on the problem
        out["solution"] = agree_a_solution(run, entry, story, problem, f"339 solution {study.key} {short}")
        solution = out["solution"]["id"]
        status, created = run.call("POST", "/v2/projects", pw.money_create(f"339 money {study.key} {short}", solution))
        lineage = (created or {}).get("lineage") if isinstance(created, dict) else None
        out["money_create"] = {"status": status, "lineage": lineage if isinstance(created, dict) else created}
        assert status == 201 and isinstance(created, dict), ("the money study on the solution", status, created)
        out["faults"].extend({"kind": "product", "what": f"the money create: {f['what']}", **f}
                             for f in pw.lineage_faults(lineage, problem=problem, solution=solution))
        money = created["projectId"]
        out["money"] = money
        w = Walk(run, money)
        out["idea_name"] = pw.idea_name(w.get("/idea"))
        if not out["idea_name"]:
            out["faults"].append({"kind": "product", "what": "the money study serves no idea name from its solution "
                                                             "(keel-cloud 261 FR-2's pre-fill)"})
        plan = w.get("/plan")
        status, persona, _ = w.call("PUT", "/persona", {"expectedRevision": plan.get("revision"),
                                                        "decider": {"kind": "SOMEONE_ELSE",
                                                                    "title": pw.DECIDER_TITLE}})
        out["persona"] = {"status": status, "decider": (persona or {}).get("decider") if isinstance(persona, dict)
                          else persona}
        assert status == 200, ("persona", status, persona)
        view, waited = wait_for(lambda: w.get("/calibration/COMMERCIAL"),
                                lambda v: v.get("state") in ("READY", "FAILED"), timeout_s=CALIBRATION_WAIT_S)
        if view.get("state") == "FAILED":
            w.call("POST", "/calibration/COMMERCIAL/retry")
            view, waited = wait_for(lambda: w.get("/calibration/COMMERCIAL"),
                                    lambda v: v.get("state") in ("READY",), timeout_s=CALIBRATION_WAIT_S)
        out["calibration"] = {"state": view.get("state"), "secs": waited,
                              "dimensions": [q.get("dimension") for q in view.get("questions") or []]}
        assert view.get("state") == "READY", view
        # the cost card (spec 330)
        status, suggestion, secs = w.call("GET", "/calibration/COMMERCIAL/existing-sacrifice")
        out["cost_suggestion"] = {"status": status, "secs": secs, "body": suggestion}
        status, saved, _ = w.call("PUT", "/calibration/COMMERCIAL", {
            "expectedRevision": w.revision(), "answers": [{"dimension": COST, "cost": dict(pw.COST)}]})
        out["cost_saved"] = status
        assert status == 200, ("the cost", status, saved)
        # the price wizard (339)
        out["wizard"] = {"faults": out["faults"]}
        last = walk_the_wizard(w, study, out["wizard"])
        if last is None or not last.get("finish"):
            return out
        judge_the_wizard(study, out["wizard"])
        status, saved, secs = w.call("PUT", "/calibration/COMMERCIAL", {
            "expectedRevision": w.revision(), "answers": [last["finish"]["answer"]]})
        out["wizard"]["save"] = {"status": status, "secs": secs, "body": saved}
        if status != 200:
            out["faults"].append({"kind": "product", "what": f"the price's save {status}", "body": saved})
            return out
        reopened = w.get("/calibration/COMMERCIAL/price")
        out["wizard"]["reopened"] = {"saved": reopened.get("saved"),
                                     "sentence": (reopened.get("finish") or {}).get("sentence"),
                                     "answers": reopened.get("answers")}
        if not reopened.get("saved") or (reopened.get("finish") or {}).get("sentence") != study.finish:
            out["faults"].append({"kind": "product", "what": "the saved price does not open at its finish (339 FR-7)",
                                  "reopened": out["wizard"]["reopened"]})
        # Buyer and payer, Purchase friction
        status, roles, secs = w.call("PUT", "/calibration/COMMERCIAL/buyer-payer",
                                     {"expectedRevision": w.revision(), "text": pw.WHO_SAYS_YES})
        out["buyer_payer"] = {"status": status, "secs": secs,
                              **({k: roles.get(k) for k in ("decidesAlone", "roles")} if isinstance(roles, dict)
                                 else {"body": roles})}
        status, steps, secs = w.call("GET", "/calibration/COMMERCIAL/purchase-steps")
        proposed = (steps or {}).get("proposedSteps") or [] if isinstance(steps, dict) else []
        out["purchase_steps"] = {"status": status, "secs": secs, "proposed": proposed}
        view = w.get("/calibration/COMMERCIAL")
        cap = ((question(view, FRICTION).get("saves") or {}).get("maxItems")) or 4
        if proposed:
            status, saved, _ = w.call("PUT", "/calibration/COMMERCIAL", {
                "expectedRevision": view.get("revision"),
                "answers": [{"dimension": FRICTION, "list": {"items": [{"label": s} for s in proposed[:cap]],
                                                             "pickedIndex": 0,
                                                             "duration": {"count": 1, "unit": "MONTHS"}}}]})
            out["purchase_friction_saved"] = {"status": status, "body": saved if status != 200 else None}
        view = w.get("/calibration/COMMERCIAL")
        out["answered"] = {q.get("dimension"): bool(q.get("answer")) for q in view.get("questions") or []}
        bp = (question(view, BUYER_PAYER).get("answer") or {}).get("list") or {}
        picked = bp.get("pickedIndex")
        out["role"] = (bp.get("items") or [{}])[picked].get("label") if isinstance(picked, int) else None
        plan = w.get("/plan")
        out["plan_complete"] = plan.get("complete")
        # the lock, on the wire
        status, receipt, secs = w.call("POST", "/lock", {"expectedRevision": plan.get("revision")})
        if status == 422 and isinstance(receipt, dict) and receipt.get("code") == "WINDOW_MISSING":
            w.call("PUT", "/context/window", {"recallWindow": fs.recall_window(_entry(stack))})
            status, receipt, secs = w.call("POST", "/lock", {"expectedRevision": w.get("/plan").get("revision")})
        locked_at = time.monotonic()
        out["lock"] = {"status": status, "secs": secs, "body": receipt if status not in (200, 201) else None}
        if status not in (200, 201):
            out["faults"].append({"kind": "product", "what": f"the lock {status}", "body": receipt})
            return out
        # 338 FR-4: WRITING until the sign-off check lands
        states: list[tuple[float, str]] = []

        def read_state():
            s = w.get("/overview").get("questionsState")
            if not states or states[-1][1] != s:
                states.append((round(time.monotonic() - locked_at, 1), s))
            return s
        state, _ = wait_for(read_state, lambda s: s in ("READY", "FAILED"), timeout_s=QUESTIONS_WAIT_S)
        out["questions"] = {"state": state, "states": states,
                            "ready_after_lock_s": states[-1][0] if state == "READY" else None}
        # what a stranger hears: the founder's dry run of each kind, and the plan's written items
        kinds = run.get(f"/v2/projects/{money}/interviewer") or []
        kinds = kinds if isinstance(kinds, list) else []
        out["kinds"] = [{k: x.get(k) for k in ("roleId", "roleLabel", "kind", "status")} for x in kinds]
        heard: dict = {}
        for kind in kinds:
            role_id = kind.get("roleId")
            tried, _ = wait_for(lambda: w.call("GET", f"/interviewer/try/{role_id}"),
                                lambda r: r[0] == 200, timeout_s=TRY_WAIT_S, every_s=5)
            if tried[0] == 200 and isinstance(tried[1], dict):
                for part in tried[1].get("parts") or []:
                    for item in part.get("items") or []:
                        heard.setdefault(item.get("dimension"), []).append(
                            {"role": kind.get("roleLabel"), "question": item.get("question"),
                             "options": [o.get("label") for o in item.get("options") or []]})
        out["heard"] = heard
        plan = w.get("/plan")
        out["written"] = {i.get("dimension"): (i.get("ask") or {}).get("question")
                          for p in plan.get("parts") or [] for i in p.get("items") or []}
        sign_off = (heard.get(BUYER_PAYER) or [{}])[0].get("question") or out["written"].get(BUYER_PAYER)
        composed = pw.composed_sign_off(study.told, out.get("role"), name=out.get("idea_name") or "it")
        out["sign_off"] = {"stored": sign_off, "composed": composed,
                           "verdict": pw.sign_off_verdict(sign_off, composed),
                           "faults": pw.sign_off_faults(sign_off, study.told, out.get("role"))}
        for f in out["sign_off"]["faults"]:
            out["faults"].append({"kind": "product", "what": f"the sign-off: {f['what']}", **f})
        # 339 FR-9: the Overview's price line
        standings = w.get("/standings")
        rows = [r for v in standings.get("vectors") or [] for r in v.get("dimensions") or []] \
            or [r for r in standings.get("dimensions") or []]
        price_row = next((r for r in rows if r.get("dimension") == PRICE), {})
        out["price_words"] = price_row.get("priceWords")
        if (out["price_words"] or "") != study.finish:
            out["faults"].append({"kind": "product", "what": "the Overview's priceWords is not the finish's sentence",
                                  "priceWords": out["price_words"], "want": study.finish})
        return out
    except Exception as stopped:  # noqa: BLE001 - one study's stop is that study's record; the next walks
        out["stopped"] = f"{type(stopped).__name__}: {str(stopped)[:800]}"
        return out
    finally:
        if w is not None:
            out["calls"] = w.calls
        context.close()


def report_markdown(meta: dict, studies: list[dict]) -> str:
    lines = [f"# e2e-339 -- the price wizard and the sign-off check on {meta.get('web_url')}", "",
             f"Started {meta.get('started')} (UTC), eval {meta.get('eval')}, {meta.get('seconds')} s.", ""]
    for s in studies:
        lines += [f"## {s['study']}: {s['what']}", ""]
        if s.get("stopped"):
            lines += [f"**Stopped**: {s['stopped']}", ""]
        sol = s.get("solution") or {}
        brand = (sol.get("brand") or {}).get("name")
        created = (s.get("money_create") or {}).get("status")
        lines += [f"- the chain (keel-cloud 340): problem {s.get('problem')} -> solution {sol.get('id')} (brand "
                  f"*{brand}*, idea/confirm {sol.get('confirm')}) -> money {s.get('money')} (create {created}); the "
                  f"idea's name served *{s.get('idea_name')}*"]
        wz = s.get("wizard") or {}
        for step in wz.get("steps") or []:
            lines.append(f"- {step['part']}: *{step['question']}* choices {step['choices']} picked {step['picked']!r}"
                         + (f" note *{step['note']}*" if step.get("note") else ""))
        if wz.get("posts"):
            lines.append(f"- POST seconds: {[p['secs'] for p in wz['posts']]}")
        fin = wz.get("finish") or {}
        lines += [f"- finish: *{fin.get('sentence')}* typical {fin.get('typical')!r} ({fin.get('typicalNote')!r})", ""]
        so = s.get("sign_off") or {}
        q = s.get("questions") or {}
        lines += [f"- questions: {q.get('states')} (READY {q.get('ready_after_lock_s')} s after the lock)",
                  f"- sign-off stored: *{so.get('stored')}*", f"- composed: *{so.get('composed')}* -> {so.get('verdict')}",
                  f"- price question: *{((s.get('heard') or {}).get(PRICE) or [{}])[0].get('question')}*",
                  f"- can they afford it: *{((s.get('heard') or {}).get(ABILITY) or [{}])[0].get('question')}*",
                  f"- Overview priceWords: *{s.get('price_words')}*", ""]
        for f in s.get("faults") or []:
            lines.append(f"- FAULT ({f.get('kind')}): {f.get('what')}")
        lines.append("")
    return "\n".join(lines)


def test_e2e_339_price_wizard(stack, browser):
    stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    bundle = RUNS_DIR / "339" / stamp
    bundle.mkdir(parents=True, exist_ok=False)
    write_versions(bundle, stack)
    started = time.monotonic()
    meta = {"started": stamp, "web_url": stack.web_base_url,
            "eval": str((_git_info(REPO_ROOT) or {}).get("commit") or "")[:7], "beats": tsc.ENTRY,
            "project_price": PROJECT_PRICE}
    studies: list[dict] = []
    try:
        for study in pw.STUDIES:
            short = time.strftime("%H%M%S", time.gmtime())
            print(f"\ne2e-339: {study.key} ...")
            studies.append(one_study(stack, browser, study, short, bundle))
            print(f"e2e-339: {study.key}: {len(studies[-1].get('faults') or [])} fault(s)"
                  + (f", stopped: {studies[-1]['stopped']}" if studies[-1].get("stopped") else ""))
    finally:
        meta["seconds"] = round(time.monotonic() - started)
        (bundle / "walk.json").write_text(json.dumps({"meta": meta, "studies": studies}, indent=1, default=str,
                                                     ensure_ascii=False), encoding="utf-8")
        (bundle / "report.md").write_text(report_markdown(meta, studies), encoding="utf-8")
        print(f"\nreport: {bundle / 'report.md'}")
    failed = [f"{s['study']}: {s.get('stopped') or ''} {[f.get('what') for f in s.get('faults') or []]}"
              for s in studies if s.get("stopped") or s.get("faults")]
    assert not failed, failed
