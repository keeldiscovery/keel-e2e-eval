"""Spec 177 FR-3: `make follow-ups-judge` -- the judge of every follow-up heard, once, on the current profile.

Two entries (keel-cloud's own fake readings -- the prototype's payroll room -- and the corpus's 03-lullaby told on the
wire in its own words, the fakes echoing them), each walked through the three stages on the local stack: a PROBLEM
project told on the wire and locked (Keel's door stood in around the lock), its people on the wire against on every
rung (the gate's No; About half the time, Now and then, Never; one pick, two, None of these); a SOLUTION project told
on the wire (`IdeaWire`) and locked, two people against on the three; a COMMERCIAL project on the solution, the persona
walked on the page as the chain walks it (`corpus_scenario`), the money calibration answered on the wire, locked, the decision-maker's
link to three people (a band below the price with Someone else had to agree, the price with a long time, I wouldn't
pay). Every follow-up served (`POST /v2/i/{token}/interview/follow-up`, the page's calls: after each answered item and at
the end, `asked` carried) is kept with the answer just given, read by code, and -- ONE PAID CALL at the end (Sonnet 5.5
at medium, `quality/readers.toml` `[follow_ups_judge]`, the key in `KEEL_ANTHROPIC_API_KEY`, never echoed) -- marked by
the judge on the founder's four rules. The sheet is written in a `finally`: `runs/<stamp>-follow-ups-judge/
follow-ups-judge.md` and, where the judge ran, a copy at `specs/177-the-follow-ups-judged/judge-sheet.md`.

A fail on the sheet is a DEFECT of keel-cloud 293: the test goes red naming it. `KEEL_FOLLOW_UPS_DRY=1` (the make
target's `DRY=1`) or no key: the walk and the sheet, nothing judged, nothing paid.

Not a `test_*.py`: `make eval` never collects it; the make target names this file.
"""

from __future__ import annotations

import json
import os
import shutil
import time
import tomllib
from pathlib import Path

import yaml

from evals import corpus_scenario as cs
from evals import three_views as tv
from evals import three_views_strangers as tvs
from harness import film_frames as ff
from harness import follow_ups as fu
from harness import interviewer_fake as fake
from harness import solution_surfaces as sol
from harness import story_screens as ss
from harness import three_surfaces as ts
from harness import vectors_screens as vs_screens
from harness.evidence import RUNS_DIR, _git_info, write_versions
from harness.steps import Recorder
from instructions import corpus as corpus_mod
from quality import film_reader
from stack import cloud_log
from stack.config import REPO_ROOT

DRY_VAR = "KEEL_FOLLOW_UPS_DRY"
LEGS = tuple((f"FR-3 177 {entry}", f"the follow-ups heard over {entry}: the problem, the solution and the money "
                                   "stages told on the wire and locked, a person against on every rung, every "
                                   "follow-up kept with the answer just given") for entry in fu.ENTRIES)
#: Spec 177 FR-3: the walk is written to keel-cloud 293's contract (104); the stack may serve past it (294: 105).
CONTRACT_177 = 104


def _sha(info: dict, n: int) -> str:
    return str((info or {}).get("commit") or "unknown")[:n]


def _entry_yaml(keel_cloud: Path, entry_id: str) -> dict:
    path = corpus_mod.corpus_dir(Path(keel_cloud)) / f"{entry_id}.yaml"
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def six_beats(beats: list[tuple[int, str]], entry_yaml: dict | None = None) -> list[tuple[int, str]]:
    """`film_frames.entry_beats` tells keel-cloud 268's seven; since 288 (spec 175) the story is six beats -- the when is
    inside beat 2 (*They need to ..., when ...*), the role's other tasks are beat 6: 268's beat 6 is dropped, its 7 is 6.
    On the fakes the other tasks are echoed as a list split on commas and *and* (`FakeStoryReadings.TASK_SPLIT`), so beat
    6 is said as the fake readings say theirs -- *They also {task}, {task}, and {task}.* -- from the entry's Importance
    rows after the founder's own (268's beat 7 joins them on semicolons, which the echo reads as one row)."""
    rows = ((((entry_yaml or {}).get("founder_calibration") or {}).get("problem.importance") or {}).get("answer") or {}
            ).get("items") or []
    others = [str(r.get("label") or "").strip() for r in rows[1:] if str(r.get("label") or "").strip()]
    out = []
    for n, words in beats:
        if n == 6:
            continue
        if n == 7:
            if others:
                said = [o[0].lower() + o[1:] for o in others]
                words = "They also " + (", ".join(said[:-1]) + ", and " + said[-1] if len(said) > 1 else said[0]) + "."
            n = 6
        out.append((n, words))
    return out


def money_calibration_on_the_wire(run: tv.Run, leg: tv.Leg, entry: str, money: str) -> dict:
    """The money calibration answered on the wire as keel-web's screens would send it (`PUT calibration/COMMERCIAL`
    with every served question's typed answer): the chain's base entry's own answers (`vectors_script.calibration_answers`
    -- the cost, the price, Buyer and payer's list, Purchase friction's), the derived Ability to pay never sent. The
    screens' walk (`corpus_scenario.leg_calibrate`) is the 157 chain's and not this spec's."""
    from harness import vectors_script as vs    # noqa: PLC0415
    view = tv.wait_calibration(run, money, "COMMERCIAL")
    served = {q.get("dimension"): q for q in view.get("questions") or []}
    answers = [a.as_wire() for a in vs.calibration_answers(run.base_entry("COMMERCIAL"), "COMMERCIAL")
               if a.dimension in served and not (served[a.dimension].get("answer"))]
    status, saved = (200, view) if not answers else run.call("PUT", f"/v2/projects/{money}/calibration/COMMERCIAL",
                                                             {"expectedRevision": view.get("revision"),
                                                              "answers": answers})
    after = tv.wait_calibration(run, money, "COMMERCIAL")
    leg.check(run, f"{entry}: the money calibration answered on the wire ({', '.join(a['dimension'] for a in answers)}) "
                   "and READY", status in (200, 201) and after.get("state") == "READY",
              screen="PUT calibration/COMMERCIAL", view="wire",
              detail={"status": status, "state": after.get("state"), "served": [(k, q.get("control")) for k, q in served.items()],
                      "refused": saved if status >= 400 else None})
    return after


def lock_with_stand_in(run: tv.Run, leg: tv.Leg, pid: str, entry: str, stage: str) -> None:
    """`three_views.lock_once`'s way (the lock bought on Keel's door by a stand-in grant, the door given back, the
    questions written on the founder's own door), with the lock's answer kept whole -- a refusal's code (UNCALIBRATED,
    CONTEXT_MISSING, PERSONA_MISSING, ONE_MORE_NEEDED, a CreditRefusal) is what the sheet then says."""
    from stack import ledger    # noqa: PLC0415
    label = f"{entry} {stage}"
    if run.remote:
        status, body = tv.press_lock(run)
        leg.check(run, f"{label}: the lock (own door) taken", status in (200, 201), screen="define/ready (lock)",
                  detail=body)
        return
    acct = run.account_id
    ledger.stand_in_keels_door(run.stack, acct, f"{pid[:8]}-door-{run.stamp}", spec=tv.STAND_IN_SPEC)
    try:
        before = ledger.now(run.stack)
        run.page.reload(wait_until="load")
        ss.pass_the_welcome(run.page)
        status, body = tv.press_lock(run)
        rows = [r for r in ledger.rows(run.stack, acct, since=before)
                if not str(r.get("idempotency_key") or "").startswith(ledger.STAND_IN_PREFIX)]
        charges = [r for r in rows if (r.get("credits") or 0) < 0]
        leg.check(run, f"{label}: locked once (POST lock {status}), the ledger's one charge the PROJECT's "
                       f"{tv.PROJECT_PRICE}", status in (200, 201) and len(charges) == 1
                  and charges[0].get("action") == "PROJECT" and charges[0].get("credits") == -tv.PROJECT_PRICE,
                  screen="define/ready (lock)", view="wire",
                  detail={"status": status, "body": body if status >= 400 else None, "charges": charges,
                          "rows": len(rows)})
    finally:
        ledger.restore_own_door(run.stack, acct, f"{pid[:8]}-restore-{run.stamp}", spec=tv.STAND_IN_SPEC)
    tv.retry_questions(run, leg, pid)


def _market(entry_yaml: dict | None) -> dict:
    return {"country": str(((entry_yaml or {}).get("market") or {}).get("country") or "US")}


def judge_config(path: Path | None = None) -> dict:
    """`quality/readers.toml` `[follow_ups_judge]`, checked as the film reader's block is (the API door alone)."""
    with Path(path or film_reader.READERS_TOML).open("rb") as handle:
        raw = tomllib.load(handle)
    cfg = dict(raw.get(fu.READER_KEY) or {})
    for key in ("model", "effort", "vendor", "door"):
        if not cfg.get(key):
            raise film_reader.Refused(f"quality/readers.toml has no {fu.READER_KEY}.{key} (spec 177 FR-3)")
    film_reader.refuse_cli(cfg["door"])
    cfg.setdefault("max_tokens", 8000)
    cfg.setdefault("timeout_s", 300)
    for key, value in (("usd_per_mtok_in", 2.0), ("usd_per_mtok_out", 10.0), ("usd_per_mtok_cache_read", 0.2)):
        cfg.setdefault(key, value)
    return cfg


# ------------------------------------------------------------------------------------------------ the projects

def problem_project(run: tv.Run, leg: tv.Leg, entry: str, entry_yaml: dict | None) -> tuple[str, dict]:
    """A PROBLEM project told on the wire (`StoryWire`: the payroll entry in the fake readings' beats, 03-lullaby in its
    own words -- `film_frames.entry_beats`, the fakes echoing them), the boxes' yes, the build, the window, the
    calibration answered at the yes, the plan, the lock once on Keel's door, the questions READY. The project id and
    the served story."""
    status, created = run.call("POST", "/v2/projects", {"name": f"177 {entry} problem {run.stamp}", "scope": "PROBLEM",
                                                        "market": _market(entry_yaml)})
    leg.check(run, f"{entry}: a PROBLEM project made on the wire (201)", status == 201 and bool(created.get("projectId")),
              screen="POST /v2/projects", view="wire", detail={"status": status})
    pid = str(created["projectId"])
    run.projects[f"177-{entry}-problem"] = pid
    run.page.goto("about:blank")
    wire = ss.StoryWire(run.call, pid)
    if entry == "payroll":
        told = wire.tell(list(ss.said_turns(run.readings)), moment=ss.moment_answer(run.readings))
        telling = "keel-cloud's fake readings script (the prototype's payroll room)"
    else:
        told = wire.tell(six_beats(ff.entry_beats(entry_yaml or {}), entry_yaml))
        telling = "the entry's own words (film_frames.entry_beats on keel-cloud 288's six beats), echoed by the fake readings"
    confirmed = wire.confirm()
    story = wire.built(timeout_s=180)
    state = (story.get("build") or {}).get("state")
    leg.check(run, f"{entry}: the story told on the wire ({telling}), the boxes' yes taken (story/confirm 200), the "
                   "build ready", confirmed["status"] == 200 and state == "ready",
              screen="the board (the yes), the build", view="wire",
              detail={"confirm": confirmed["status"], "build": state, "beats": [b["turn"] for b in told],
                      "failedScene": (story.get("build") or {}).get("failedScene")})
    tv.window_then_ready(run, leg, pid, f"{entry} problem", wire=True)
    j = run.journey(f"177-{entry}-problem", "PROBLEM", pid)
    cs.plan_complete(j)
    run.page.goto(f"{run.web}/p/{pid}/define/ready/interviewer", wait_until="load")
    ss.pass_the_welcome(run.page)
    lock_with_stand_in(run, leg, pid, entry, "problem")
    ready = (run.get(f"/v2/projects/{pid}/overview") or {}).get("questionsState")
    leg.check(run, f"{entry}: the problem study locked and the questions READY", ready == "READY",
              screen="GET overview", view="wire", detail={"questionsState": ready})
    return pid, story


def solution_project(run: tv.Run, leg: tv.Leg, entry: str, entry_yaml: dict | None, problem: str,
                     story: dict) -> tuple[str, dict]:
    """A SOLUTION project on the problem's, told on the wire (`IdeaWire`: the payroll entry in keel-cloud's fake idea
    script under the brand Runcheck, 03-lullaby in its own words -- `film_frames.entry_idea_beats`), the board's yes,
    the build, the pilot's yes, the SOLUTION calibration written at the yes, the plan, the lock once. The project id
    and the brand."""
    status, created = run.call("POST", "/v2/projects", {"name": f"177 {entry} solution {run.stamp}", "scope": "SOLUTION",
                                                        "market": _market(entry_yaml), "parentProjectId": problem})
    leg.check(run, f"{entry}: a SOLUTION project made on the problem's (201, lineage)", status == 201
              and ((created.get("lineage") or {}).get("problemProjectId") == problem),
              screen="POST /v2/projects", view="wire", detail={"status": status, "lineage": created.get("lineage")})
    solution = str(created["projectId"])
    run.projects[f"177-{entry}-solution"] = solution
    run.load_runtime("SOLUTION")
    wire = ss.IdeaWire(run.call, solution)
    if entry == "payroll":
        script = ss.idea_scripts(run.readings)
        brand = {"name": ss.IDEA_NAME, "tagline": ss.IDEA_TAGLINE, "colour": ss.IDEA_COLOUR}
        beats = [(1, script["workflow"]), (2, script["setup_none"]), (3, script["limits"]), (4, script["joy"])]
        then = {1: [script["first_step"]] if script.get("first_step") else [], 3: [script["match"]], 4: [script["joy"]]}
    else:
        composed = ff.entry_idea_beats(entry_yaml or {}, story)
        brand = dict(composed["brand"])
        beats, then = list(composed["beats"]), {n: list(w) for n, w in composed["then"].items()}
        # the fakes echo beat 2 whole as the one setup row (FakeStoryReadings, keel-cloud 288 FR-9), so the setup is said
        # as its first row alone, opening on *to* -- what Adoption friction's question and follow-up then say in -ing form
        setup = list(composed.get("setup") or [])
        if setup:
            beats = [(n, f"To {setup[0][0].lower() + setup[0][1:]}." if n == 2 else w) for n, w in beats]
    stamped = wire.stamp()
    branded = wire.brand(name=brand["name"], colour=brand.get("colour"), tagline=brand.get("tagline"))
    leg.check(run, f"{entry}: the problem's film stamped as played, the brand typed ({brand['name']})",
              stamped.get("status") == 200 and (branded.get("status") or 500) < 300, screen="PUT idea/brand",
              view="wire", detail={"stamp": stamped.get("status"), "brand": branded.get("status")})
    told = wire.tell(beats, then)
    confirmed = wire.confirm()
    view = wire.built(timeout_s=240)
    state = (view.get("build") or {}).get("state")
    leg.check(run, f"{entry}: the four beats told on the wire, the board's yes (idea/confirm 200), the build ready",
              confirmed.get("status") == 200 and state == "ready", screen="the idea's board, the build", view="wire",
              detail={"confirm": confirmed.get("status"), "build": state, "beats": [b["turn"] for b in told],
                      **{k: (view.get("build") or {}).get(k) for k in ("failedChapter", "failedScene", "failedReason")}})
    pilot = wire.pilot(True)
    leg.check(run, f"{entry}: the pilot ask answered yes (PUT idea/pilot 200)", (pilot.get("status") or 500) < 300,
              screen="PUT idea/pilot", view="wire", detail={"status": pilot.get("status")}, stop=False)
    calibration = tv.wait_calibration(run, solution, "SOLUTION")
    leg.check(run, f"{entry}: the SOLUTION calibration answered at the board's yes",
              vs_screens.solution_calibration_answered(calibration), screen="calibration/SOLUTION", view="wire",
              detail={"state": calibration.get("state"), "total": calibration.get("total"),
                      "answered": calibration.get("answered")})
    j = run.journey(f"177-{entry}-solution", "SOLUTION", solution)
    cs.plan_complete(j)
    run.page.goto(f"{run.web}/p/{solution}/define/ready/interviewer", wait_until="load")
    ss.pass_the_welcome(run.page)
    lock_with_stand_in(run, leg, solution, entry, "solution")
    ready = (run.get(f"/v2/projects/{solution}/overview") or {}).get("questionsState")
    leg.check(run, f"{entry}: the solution study locked and the questions READY", ready == "READY",
              screen="GET overview", view="wire", detail={"questionsState": ready})
    return solution, {**brand, "setup": list((wire.idea() or {}).get("setup") or [])}


def money_project(run: tv.Run, leg: tv.Leg, entry: str, entry_yaml: dict | None, solution: str, brand: dict) -> str:
    """A COMMERCIAL project on the solution's (the money start's *Use {name}*, made on the wire), the orb moment and
    the persona step on the page, the money calibration and the plan as the chain walks them (`corpus_scenario`), the
    lock once, the questions READY. The project id."""
    status, created = run.call("POST", "/v2/projects", {"name": f"177 {entry} money {run.stamp}", "scope": "COMMERCIAL",
                                                        "market": _market(entry_yaml), "parentProjectId": solution})
    leg.check(run, f"{entry}: a COMMERCIAL project made on the solution's (201, lineage)", status == 201
              and ((created.get("lineage") or {}).get("solutionProjectId") == solution),
              screen="POST /v2/projects", view="wire", detail={"status": status, "lineage": created.get("lineage")})
    money = str(created["projectId"])
    run.projects[f"177-{entry}-money"] = money
    run.load_runtime("COMMERCIAL")
    landed = None
    try:
        run.page.goto(f"{run.web}/p/{money}", wait_until="load")
        replay = ss.MoneyReplay(run.page, run.recorder, run.web).walk()
        landed = replay.get("landed")
    except Exception as missed:  # noqa: BLE001 - the replay is not this spec's: the persona step is reached by its address
        leg.notes.append(f"{entry}: the money start's orb moment not walked ({type(missed).__name__}: "
                         f"{str(missed)[:200]}); the persona step opened by its address")
    if not landed or not str(landed).endswith("/define/persona"):
        run.page.goto(f"{run.web}/p/{money}/define/persona", wait_until="load")
    ss.pass_the_welcome(run.page)
    j = run.journey(f"177-{entry}-money", "COMMERCIAL", money)
    idea_view = run.get(f"/v2/projects/{money}/idea") or {}
    j.idea_name = str(idea_view.get("shortName") or idea_view.get("what") or brand.get("name") or "")
    j.idea_what_it_is = idea_view.get("whatItIs")
    j.idea_line = idea_view.get("line") or None
    cs.leg_persona(j)
    money_calibration_on_the_wire(run, leg, entry, money)
    cs.plan_complete(j)
    run.page.goto(f"{run.web}/p/{money}/define/ready/interviewer", wait_until="load")
    ss.pass_the_welcome(run.page)
    lock_with_stand_in(run, leg, money, entry, "money")
    ready = (run.get(f"/v2/projects/{money}/overview") or {}).get("questionsState")
    leg.check(run, f"{entry}: the money study locked and the questions READY", ready == "READY",
              screen="GET overview", view="wire", detail={"questionsState": ready})
    return money


# ------------------------------------------------------------------------------------------------ the people

def whys_on_the_wire(run: tv.Run, token: str, answers: list[dict], *, recency: bool, first_empty: bool = False,
                     cap: int = ts.MAX_FOLLOW_UPS) -> list[dict]:
    """The follow-up route as the page calls it (keel-cloud 270 FR-2, 272 FR-2): after the gate's No with no answer
    (`first_empty`), after each answered item with the answers so far, and at the end with them all -- each time with
    the rungs already asked -- until 204 or the cap. Every `FollowUpQuestion` served, whole, with `at`."""
    asked: list[dict] = []
    path = f"/v2/i/{token}/interview/follow-up"

    def ask(so_far: list[dict], at: str) -> bool:
        if len(asked) >= cap:
            return False
        status, body = tvs.stranger_call(run, "POST", path, {"answers": so_far, "recency": recency,
                                                             "asked": [a["dimension"] for a in asked]})
        if status == 200 and body and body.get("dimension"):
            asked.append({**body, "at": at, "status": status})
            return True
        return False
    if first_empty:
        ask([], "after the No")
    for k in range(len(answers)):
        ask(answers[:k + 1], f"after item {k + 1}")
    while ask(answers, "at the end"):
        pass
    return asked


def _answer_on(rung: str, answers: list[dict], interview: dict, *, gate: bool | None) -> tuple[str | None, str]:
    """The question the person answered on `rung` and what they answered, in words -- the gate's for Prevalence."""
    if rung == ts.PREVALENCE:
        gate_q = ((interview.get("gate") or {}).get("question")) or ts.GATE_EXAMPLE
        return gate_q, "No" if gate is False else "Yes"
    for a in answers:
        if fu.dimension_of(a, interview) == rung:
            return fu.item_question(a, interview), fu.answer_said(a, interview)
    return None, "(no answer on this rung)"


def one_person(run: tv.Run, leg: tv.Leg, *, entry: str, stage: str, project: str, link: dict, person: dict, n: int,
               own: str | None, tasks: list[str], rows: list[dict], faults: list[str]) -> dict:
    """One person on the wire: the link read, the answers made, every why heard, the response sent (201), the detail's
    stored `question` read back; one row per follow-up heard, read by code, kept for the judge."""
    token = tvs.token_of(link["url"])
    interview, _ = tvs.read_served(run, link["url"])
    gate: bool | None = None
    if stage == "problem":
        gate = bool(person["gate"])
        answers = fu.problem_answers(person, interview, other_tasks=tasks, own_label=own)
        whys = whys_on_the_wire(run, token, answers, recency=gate, first_empty=not gate)
        body: dict = {"format": "TEXT", "recency": gate, "answers": answers}
        if gate:
            body["story"] = ts.STORIES[n % len(ts.STORIES)]
        body["followUps"] = [{"dimension": w["dimension"], "text": ts.why_said(w), "how": "RECORDED"} for w in whys]
    elif stage == "solution":
        answers = sol.answers_for(person, interview)
        whys = whys_on_the_wire(run, token, answers, recency=True)
        body = sol.response_for(person, interview, fmt="TEXT", whys=whys)
    else:
        answers = fu.money_answers(person, interview)
        whys = whys_on_the_wire(run, token, answers, recency=True)
        body = {"format": "TEXT", "recency": True, "answers": answers,
                "followUps": [{"dimension": w["dimension"], "text": fu.MONEY_WHY_SAID.get(w["dimension"], "Because."),
                               "how": "RECORDED"} for w in whys]}
    status, answer = tvs.stranger_call(run, "POST", f"/v2/i/{token}/interview/response", body)
    got = [w["dimension"] for w in whys]
    who = f"{entry} · {stage} · {person['who']}"
    served = {d: {"question": ts.item_of(interview, d).get("question"),
                  "options": [o.get("label") for o in ts.item_of(interview, d).get("options") or []]}
              for d in ([ts.FREQUENCY, ts.IMPORTANCE] if stage == "problem" else list(sol.SOLUTION_DIMENSIONS)
                        if stage == "solution" else list(fu.MONEY_DIMENSIONS))}
    leg.check(run, f"{who}: owed {', '.join(person['owed']) or 'nothing'} -- the whys served in that order "
                   f"({', '.join(got) or 'none'}), the response taken (201)",
              got == person["owed"] and status == 201, screen="POST follow-up / response", view="wire",
              detail={"whys": [{k: w.get(k) for k in ("dimension", "text", "spoken", "clip", "at")} for w in whys],
                      "status": status, "refused": answer, "answers": answers,
                      "answered": [fu.answer_said(a, interview) for a in answers], "served": served}, stop=False)
    invitation = link.get("invitationId") or tvs.invitation_of(run, project, link["url"])
    detail = run.get(f"/v2/projects/{project}/invitations/{invitation}") or {} if invitation else {}
    stored = {str(f.get("dimension")): f.get("question") for f in ts.follow_ups_of(detail)}
    fallbacks = fu.served_fallbacks(interview)
    tag = "pay" if entry == "payroll" else "lul"
    gate_q = ((interview.get("gate") or {}).get("question")) or ((interview.get("check") or {}).get("question"))
    for k, w in enumerate(whys):
        rung = str(w.get("dimension"))
        asked_q, said = _answer_on(rung, answers, interview, gate=gate)
        # what the person said before this rung's answer: the gate (or the decision-maker's check), the story, the
        # items answered earlier in the walk -- the conversation the judge reads the line in
        context = []
        if stage == "problem":
            context.append(f"the gate ({gate_q or 'did this happen to you in the window?'}): {'Yes' if gate else 'No'}")
            if gate:
                context.append("then told the story of that time in their own words")
        else:
            context.append("the check before the films: Yes, this happens to people like them" if stage == "solution"
                           else "the decision-maker's check: Yes")
        for a in answers:
            d = fu.dimension_of(a, interview)
            if d == rung or d is None:
                break
            context.append(f"{fu.item_question(a, interview)} -> {fu.answer_said(a, interview)}")
        clip = tvs.fetch_clip(run, (w.get("clip") or {}).get("url")) if (w.get("clip") or {}).get("url") else {}
        read = fu.code_reads(w, answer=said, fallback=fallbacks.get(rung), stored=stored.get(rung))
        read["clip_fetched"] = clip.get("status") == 200 and "audio" in str(clip.get("type") or "")
        row = {"id": f"{tag}-{stage}-{n}{'abcd'[k] if k < 4 else k}", "entry": entry, "stage": stage, "rung": rung,
               "who": person["who"], "asked": asked_q, "answer": said, "heard": w.get("text"),
               "spoken": w.get("spoken"), "clip": w.get("clip"), "at": w.get("at"), "fallback": fallbacks.get(rung),
               "stored": stored.get(rung), "code": read, "context": context}
        rows.append(row)
        for fault in fu.code_faults(read, rung):
            faults.append(f"{row['id']} ({who}): {fault}")
        if (w.get("clip") or {}).get("url") and not read["clip_fetched"]:
            faults.append(f"{row['id']} ({who}): the clip {(w.get('clip') or {}).get('url')} did not play "
                          f"({clip.get('status')}, {clip.get('type')})")
    return {"who": person["who"], "stage": stage, "entry": entry, "owed": person["owed"], "whys": got, "status": status,
            "invitation": invitation, "answered": [fu.answer_said(a, interview) for a in answers], "served": served}


def walk_entry(run: tv.Run, leg: tv.Leg, entry: str, rows: list[dict], faults: list[str], walks: list[dict]) -> None:
    """One entry through the three stages: the projects, the people on the wire, every follow-up heard kept."""
    entry_yaml = None if entry == "payroll" else _entry_yaml(run.stack.keel_cloud, entry)
    run.load_runtime("PROBLEM", extra={"INTERPRET": [ts.ANCHORED] * 12})
    problem, story = problem_project(run, leg, entry, entry_yaml)
    run.load_runtime("PROBLEM", extra={"INTERPRET": [ts.ANCHORED] * 12})
    own, tasks, _ = tvs.owner_row_and_tasks(run, problem)
    links = tvs.make_links(run, problem, [f"177 {entry} problem {n} {run.stamp}" for n in range(1, len(fu.PROBLEM_PEOPLE) + 1)])
    for n, (person, link) in enumerate(zip(fu.PROBLEM_PEOPLE, links), 1):
        walks.append(one_person(run, leg, entry=entry, stage="problem", project=problem, link=link, person=person, n=n,
                                own=own, tasks=tasks, rows=rows, faults=faults))
    solution, brand = solution_project(run, leg, entry, entry_yaml, problem, story)
    run.load_runtime("SOLUTION")
    links = tvs.make_links(run, solution, [f"177 {entry} solution {n} {run.stamp}" for n in range(1, len(fu.SOLUTION_PEOPLE) + 1)])
    for n, (person, link) in enumerate(zip(fu.SOLUTION_PEOPLE, links), 1):
        walks.append(one_person(run, leg, entry=entry, stage="solution", project=solution, link=link, person=person,
                                n=n, own=own, tasks=tasks, rows=rows, faults=faults))
    money = money_project(run, leg, entry, entry_yaml, solution, brand)
    run.load_runtime("COMMERCIAL")
    links = tvs.make_links(run, money, [f"177 {entry} money {n} {run.stamp}" for n in range(1, len(fu.MONEY_PEOPLE) + 1)],
                           decider=True)
    for n, (person, link) in enumerate(zip(fu.MONEY_PEOPLE, links), 1):
        walks.append(one_person(run, leg, entry=entry, stage="money", project=money, link=link, person=person, n=n,
                                own=own, tasks=tasks, rows=rows, faults=faults))


# ------------------------------------------------------------------------------------------------ the run

def test_e2e_177_follow_ups_judged(stack, browser):
    cloud = _git_info(stack.keel_cloud)
    web = _git_info(stack.keel_web)
    stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    bundle = RUNS_DIR / f"{stamp}-follow-ups-judge"
    bundle.mkdir(parents=True, exist_ok=False)
    write_versions(bundle, stack)
    recorder = Recorder(bundle)
    run = tv.Run(stack, browser, recorder, bundle, legs=LEGS)
    log_from = cloud_log.offset(stack) if not getattr(stack, "is_remote", False) else 0
    started = time.monotonic()
    dry = bool((os.environ.get(DRY_VAR) or "").strip())
    key = (os.environ.get(film_reader.KEY_NAME) or "").strip()
    rows: list[dict] = []
    faults: list[str] = []
    walks: list[dict] = []
    notes: list[str] = []
    judged: dict[str, dict] = {}
    cost: dict | None = None
    sheet_path = bundle / fu.SHEET_NAME
    try:
        run.open()
        contract = run.__dict__.get("contract_read")
        notes.append(f"the stack's keel-cloud serves contract {contract} (the walk is written to {CONTRACT_177}, "
                     "keel-cloud 293)")
        digests = fake.respondent_instruction_digests(Path(run.stack.keel_cloud))
        pinned = fake.respondent_instruction_faults(Path(run.stack.keel_cloud))
        notes.append("the respondent instruction files' sha256 " + ("unchanged (293 FR-7)" if not pinned
                                                                     else f"MOVED: {pinned}") + f": {digests}")
        for entry, (leg_id, _) in zip(fu.ENTRIES, LEGS):
            tv.timed(run, leg_id, lambda leg, entry=entry: walk_entry(run, leg, entry, rows, faults, walks))
    finally:
        try:
            run.close()
        finally:
            (bundle / "follow-ups-heard.json").write_text(json.dumps({"rows": rows, "walks": walks, "faults": faults},
                                                                     indent=1, default=str), encoding="utf-8")
            text = None
            path = cloud_log.path_of(stack)
            if not getattr(stack, "is_remote", False) and path is not None and path.exists():
                with path.open("rb") as fh:
                    fh.seek(log_from)
                    text = fh.read().decode("utf-8", errors="replace")
            log_lines = fu.log_lines_of(text)
            cfg = judge_config()
            if rows and not dry and key:
                door = film_reader.FilmDoor(cfg, bundle)
                prompt = fu.judge_prompt(rows)
                result = door.ask("follow-ups-judge", {"body": fu.judge_body(cfg, prompt), "text": prompt})
                cost = {"cost_usd": result.get("cost_usd"), "seconds": result.get("seconds"),
                        **(result.get("usage") or {})}
                if result.get("error"):
                    notes.append(f"the judge's call failed: {result['error']}")
                else:
                    try:
                        judged = fu.parse_judgement(result.get("answer"))
                    except ValueError as unread:
                        notes.append(f"the judge's answer could not be read: {unread}")
            elif not rows:
                notes.append("no follow-up was heard: nothing to judge")
            else:
                notes.append("the judge not run: " + ("DRY" if dry else f"no {film_reader.KEY_NAME} in the shell"))
            meta = {"cloud": _sha(cloud, 8), "web": _sha(web, 8), "eval": _sha(_git_info(REPO_ROOT), 7),
                    "profile": getattr(stack, "profile", "?"), "started": stamp,
                    "seconds": round(time.monotonic() - started), "bundle": str(bundle.relative_to(REPO_ROOT)),
                    "contract": run.__dict__.get("contract_read"), "model": cfg.get("model"),
                    "effort": cfg.get("effort"), "door": cfg.get("door")}
            for leg in run.legs.values():
                if leg.status != "green":
                    notes.append(f"{leg.id}: {leg.status} -- {leg.why}")
                notes.extend(f"{leg.id}: {n}" for n in leg.notes)
            sheet = fu.sheet_markdown(meta, rows, judged, log_lines=log_lines, faults=faults, notes=notes, cost=cost)
            sheet_path.write_text(sheet, encoding="utf-8")
            if judged:
                fu.SPEC_SHEET.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(sheet_path, fu.SPEC_SHEET)
            print(f"\nsheet: {sheet_path}" + (f"\ncopy: {fu.SPEC_SHEET}" if judged else "") +
                  f"\nfollow-ups heard: {len(rows)}; judged: {len(judged)}; "
                  f"fails: {sum(1 for j in judged.values() if j.get('verdict') == fu.FAIL)}; code faults: {len(faults)}"
                  + (f"; cost ${cost.get('cost_usd')}" if cost else ""))
    missed = [f"{leg.id}: {leg.status} {leg.why}" for leg in run.legs.values() if leg.status != "green"]
    assert not missed, "\n".join(missed)
    assert not faults, "defects code names on the wire (keel-cloud 293):\n" + "\n".join(faults)
    if not dry and key:
        unjudged = [r["id"] for r in rows if r["id"] not in judged]
        assert judged and not unjudged, f"the judge did not mark every follow-up heard: {unjudged or 'nothing judged'}"
        defects = [f"{r['id']} ({r['rung']}): {judged[r['id']].get('reason')}" for r in rows
                   if judged.get(r["id"], {}).get("verdict") == fu.FAIL]
        assert not defects, "DEFECTS of keel-cloud 293 (the judge's fails):\n" + "\n".join(defects)
