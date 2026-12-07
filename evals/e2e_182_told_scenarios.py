"""Spec 182: `make e2e-182` -- the told scenarios, end to end, on a live Keel (`PROFILE=remote`: the staging twin).

One PROBLEM study of the dock / transload case (back-test entry 12-transload) told on **Keel's door**: a founder outside
`fake-for` registered on the stub (`@keel-backtest.test`, so Keel's AI reads every story -- `run_film.PAID_DOMAIN`),
signed up through `/signup`, the project made on the wire, the entry's beats told on the wire as the page sends them
(`story_screens.StoryWire`; the seven beats of keel-cloud 319 led by the served `next`, `told_scenarios.FOUNDER_BEATS`), the boxes' yes, the build waited for,
the lock pressed on the ready page (`film_strangers.lock_project`, `press_on_the_ready_page`). Then six TEXT links, one
a scripted stranger (`evals/told_scenarios.STRANGERS`), each answered on the wire as the page sends it (the interview
read, the follow-ups asked on the route with the rungs already asked, the response posted typed) and, before the next
one answers, the founder's results read once they have settled -- the told card (`BriefFacts.problem.told`), the ways
panel (`Overview.ways`), the stranger's own record (`InvitationDetail`). Each scenario is judged on the change its
stranger made (`told_scenarios.judge`).

**It spends money**: Keel's own AI on the twin (the founder's story, the film's pictures, the questions, six stories
read, the groupings) -- about $2 a run by spec 182's estimate; never in `make eval`, `make unit`, the matrix or a
schedule (not a `test_*.py`). It writes to the twin (one founder, one project, six answers) and deletes nothing.

Writes `runs/182/<stamp>/report.md`, `snapshots.json` and the bundle beside them.
"""

from __future__ import annotations

import json
import time
from pathlib import Path

import pytest
import yaml

import os

from evals import insight_topics as itp
from evals import told_scenarios as tsc
from harness import film_frames as ff
from harness import film_strangers as fs
from harness import story_screens as ss
from harness.browser import Auth
from harness.evidence import RUNS_DIR, _git_info, write_versions
from harness.steps import Recorder
from instructions import corpus as corpus_mod
from stack import remote
from stack.config import REPO_ROOT

#: Outside keel-cloud's `fake-for` (the twin's default lists `keel-e2e-eval.test`): Keel's AI reads every story.
PAID_DOMAIN = "keel-backtest.test"
#: keel-cloud 258: what the first lock buys on a Keel's-AI account.
PROJECT_PRICE = 2000
#: How long the build (the pictures on the vendor) and one stranger's readings are given.
BUILD_WAIT_S = 900
SETTLE_WAIT_S = 300

#: Spends Keel's own AI on the twin: never collected by `make eval` (no `test_*.py`), and marked so besides.
pytestmark = pytest.mark.live


def _entry(stack) -> dict:
    path = corpus_mod.backtest_dir(stack.keel_cloud) / f"{tsc.ENTRY}.yaml"
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def _poll(read, *, timeout_s: float, every_s: float = 3.0):
    """`read()` -> (done, value), until done or the time out; the last value either way, and the seconds waited."""
    started = time.monotonic()
    done, value = read()
    while not done and time.monotonic() - started < timeout_s:
        time.sleep(every_s)
        done, value = read()
    return value, round(time.monotonic() - started, 1)


def tell_by_next(wire) -> list[dict]:
    """The founder's seven beats on the wire, led by the served `next` (keel-cloud 319): beat 1 first; each beat's words
    put (`PUT story/turns/{n}`), its one `ask` answered once, an open beat (4, 7) closed by `done: true` where `next`
    stays on it; then the beat `next` names, until `check` (the boxes). A refused beat stops the walk by name."""
    told: list[dict] = []
    n, guard = 1, 0
    while guard < 20:
        guard += 1
        put = wire._w("PUT", f"story/turns/{n}", {"text": tsc.FOUNDER_BEATS[n]})
        if (put.get("status") or 500) >= 400:
            raise AssertionError(f"beat {n} refused on the wire {put.get('status')}: {put.get('body')}")
        body = put.get("body") or {}
        if body.get("ask") and tsc.next_beat(body) == str(n) and n in tsc.BEAT_ASK_ANSWER:
            put = wire._w("PUT", f"story/turns/{n}", {"text": tsc.BEAT_ASK_ANSWER[n]})
            body = put.get("body") or {}
        if tsc.next_beat(body) == str(n) and n in tsc.OPEN_BEATS:
            put = wire._w("PUT", f"story/turns/{n}", {"done": True})
            body = put.get("body") or {}
        nxt = tsc.next_beat(body)
        told.append({"turn": n, "next": nxt, "ask": body.get("ask"), "readback": body.get("readback")})
        if not nxt.isdigit():
            return told
        if int(nxt) == n:
            raise AssertionError(f"beat {n} stays open after its words and done: {body}")
        n = int(nxt)
    raise AssertionError(f"the beats did not reach the boxes in 20 turns: {told}")


def walk_whys(run, token: str, answers: list[dict], frequency_item: str | None) -> list[dict]:
    """The follow-ups as the page asks them (keel-cloud 270 FR-2, 327): after Frequency's answer with that answer, then
    at the end with every answer -- each time with the rungs already asked -- until 204 or three are asked."""
    from evals import three_views_strangers as tvs                         # noqa: PLC0415
    asked: list[dict] = []
    path = f"/v2/i/{token}/interview/follow-up"

    def ask(so_far: list[dict], at: str) -> bool:
        if len(asked) >= tsc.MAX_FOLLOW_UPS:
            return False
        status, body = tvs.stranger_call(run, "POST", path, {"answers": so_far, "recency": True,
                                                             "asked": [a["dimension"] for a in asked]})
        if status == 200 and body and body.get("dimension"):
            asked.append({"dimension": body.get("dimension"), "text": body.get("text"), "at": at})
            return True
        return False
    freq = [a for a in answers if frequency_item and a.get("itemId") == frequency_item]
    if freq:
        ask(freq, "after Frequency")
    while ask(answers, "at the end"):
        pass
    return asked


#: The first read of a link speaks every passage not yet spoken (keel-cloud 267 judgement call 6) -- on Keel's real
#: voice that took past `three_views_strangers.interview_of`'s 20 s on the first live run (2026-12-06 18:43 ET); the read
#: is idempotent, so it is given longer and tried again.
READ_TIMEOUT_MS = 90_000
READ_TRIES = 4


def read_link(run, url: str, *, timeout_s: float = 120) -> dict:
    """The link's interview as a stranger reads it (no cookie), read again until `interviewer` is served."""
    token = url.rstrip("/").split("/")[-1].split("?")[0]
    last: Exception | None = None
    deadline = time.monotonic() + timeout_s
    interview: dict = {}
    for _ in range(READ_TRIES):
        stranger = run.browser.new_context()
        try:
            interview = stranger.request.get(f"{run.cloud}/v2/i/{token}/interview", timeout=READ_TIMEOUT_MS).json()
            if interview.get("interviewer") or time.monotonic() > deadline:
                return interview
            time.sleep(3)
        except Exception as e:  # noqa: BLE001 - a slow first read (the passages spoken): read again
            last = e
        finally:
            stranger.close()
    if interview:
        return interview
    raise AssertionError(f"the link's interview could not be read in {READ_TRIES} tries: {last}")


def answer_one(run, project_id: str, stranger, link: dict, own, tasks, before: dict) -> tuple[dict, tuple, float]:
    """One stranger on their link, as the six are walked: read, answered typed with their whys, then the founder's
    results read until settled (the told card counting them). Returns (the walk, the results read, seconds waited)."""
    from evals import three_views_strangers as tvs                         # noqa: PLC0415
    token = tvs.token_of(link["url"])
    interview = read_link(run, link["url"])
    answers = tsc.answers_for(stranger, interview, own_label=own, other_tasks=tasks)
    whys = walk_whys(run, token, answers, tsc.item_of(interview, tsc.PROBLEM_FREQUENCY).get("itemId"))
    body = tsc.response_body(stranger, answers, whys)
    status, refused = tvs.stranger_call(run, "POST", f"/v2/i/{token}/interview/response", body)
    walk = {"stranger": stranger.key, "status": status, "refused": refused, "whys": whys, "sent": body}

    def read():
        got = read_results(run, project_id, link.get("invitationId"))
        return (status != 201 or not tsc.settled(*got, before)), got
    got, waited = _poll(read, timeout_s=SETTLE_WAIT_S, every_s=1.0)
    return walk, got, waited


def settled_insights(run, project_id: str, quote: str | None = None) -> tuple[dict, float]:
    """The standings once no Insights card is GROUPING (keel-cloud 334: 10-30 s a dimension) and, given a stranger's
    words, once they are in a topic of the Importance card (`insight_topics.placed`), or at the time out."""
    def read():
        standings = run.get(f"/v2/projects/{project_id}/standings") or {}
        done = not itp.grouping(standings) and (quote is None or itp.placed(standings, tsc.PROBLEM_IMPORTANCE, quote))
        return done, standings
    return _poll(read, timeout_s=itp.GROUPING_WAIT_S, every_s=3.0)


def insights_leg(run, project_id: str, bundle: Path) -> dict:
    """Spec 182 amendment (keel-cloud 334): the Insights topics after the six, judged; then two more strangers on the
    Importance card -- one whose reason is an existing topic's (JOIN), one whose reason is new (NEW)."""
    from evals import three_views_strangers as tvs                         # noqa: PLC0415
    out: dict = {}
    standings, waited = settled_insights(run, project_id)
    out["after_six"] = {"waited_s": waited, "grouping": itp.grouping(standings), "cards": itp.cards(standings)}
    out["faults"] = {c["dimension"]: itp.card_faults(c) for c in out["after_six"]["cards"] if itp.card_faults(c)}
    own, tasks, _ = tvs.owner_row_and_tasks(run, project_id)
    links = tvs.make_links(run, project_id, [itp.JOIN.name, itp.NEW.name])
    before = tsc.snapshot(*read_results(run, project_id, None))
    for stranger, link, judge in ((itp.JOIN, links[0], itp.judge_join), (itp.NEW, links[1], itp.judge_new)):
        card_before = itp.importance(run.get(f"/v2/projects/{project_id}/standings") or {})
        walk, got, waited_told = answer_one(run, project_id, stranger, link, own, tasks, before)
        before = tsc.snapshot(*got)
        standings, waited = settled_insights(run, project_id, stranger.whys[tsc.PROBLEM_IMPORTANCE])
        card_after = itp.importance(standings)
        verdict = judge(card_before, card_after, stranger.whys[tsc.PROBLEM_IMPORTANCE])
        out[stranger.key] = {"status": walk["status"], "whys": [w.get("dimension") for w in walk["whys"]],
                             "told_waited_s": waited_told, "insights_waited_s": waited,
                             "before": card_before, "after": card_after, "passed": verdict.passed,
                             "checks": [{"what": w, "ok": ok, "served": sv} for w, ok, sv in verdict.checks]}
        out[f"{stranger.key}_faults"] = itp.card_faults(card_after)
    (bundle / "insights.json").write_text(json.dumps(out, indent=1, default=str, ensure_ascii=False), encoding="utf-8")
    (bundle / "insights.md").write_text(itp.report_markdown(out), encoding="utf-8")
    return out


def insights_passed(out: dict) -> list[str]:
    failed = [f"Insights topic faults on {d}: {f}" for d, f in (out.get("faults") or {}).items()]
    failed += [f"{k}: " + "; ".join(c["what"] for c in out[k]["checks"] if not c["ok"])
               for k in ("join", "new") if k in out and not out[k]["passed"]]
    return failed


def read_results(run, project_id: str, invitation: str | None) -> tuple[dict, dict, dict]:
    standings = run.get(f"/v2/projects/{project_id}/standings") or {}
    overview = run.get(f"/v2/projects/{project_id}/overview") or {}
    detail = (run.get(f"/v2/projects/{project_id}/invitations/{invitation}") or {}) if invitation else {}
    return standings, overview, detail


def test_e2e_182_told_scenarios(stack, browser):
    if ON_PROJECT:
        pytest.skip("KEEL_182_PROJECT set: the Insights leg alone on that project")
    stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    bundle = RUNS_DIR / "182" / stamp
    bundle.mkdir(parents=True, exist_ok=False)
    write_versions(bundle, stack)
    recorder = Recorder(bundle)
    started = time.monotonic()
    meta: dict = {"started": stamp, "profile": getattr(stack, "profile", "?"), "web_url": stack.web_base_url,
                  "eval": str((_git_info(REPO_ROOT) or {}).get("commit") or "")[:7]}
    verdicts: list[tsc.Verdict] = []
    link_checks: list[tsc.Check] = []
    snapshots: list[dict] = []
    walks: list[dict] = []
    #: The coordinator, 2026-12-06: how long the told card took to count each stranger after their answer (seconds
    #: from the response's 201, read every second) -- the lag a founder watching the page sees.
    lags: list[dict] = []
    context = browser.new_context()
    try:
        page = context.new_page()
        if getattr(stack, "is_remote", False):
            page.set_default_navigation_timeout(90_000)
        short = time.strftime("%H%M%S", time.gmtime())
        founder = remote.register_cell_identity(
            stack, f"e2e-182 · told scenarios · {time.strftime('%Y-%m-%d', time.gmtime())}",
            name=f"Told Founder {short}", id=f"told-182-{short}", email=f"told-182-{short}@{PAID_DOMAIN}")
        meta["founder"] = founder.id
        Auth(page, recorder, stack.web_base_url).sign_up(founder)
        run = fs.FilmRun(stack=stack, browser=browser, recorder=recorder, context=context, page=page, stamp=short)
        me = run.get("/v2/me") or {}
        meta["aiPath"], meta["credits_before"] = me.get("aiPath"), me.get("creditsAvailable")
        with recorder.step("spec 182: the founder is on Keel's door (aiPath KEEL), outside fake-for", party="founder",
                           kind="assert") as h:
            h.record_assert({"aiPath": "KEEL"}, {k: me.get(k) for k in ("aiPath", "email", "creditsAvailable")})
            assert me.get("aiPath") == "KEEL", me
        entry = _entry(stack)
        status, created = run.call("POST", "/v2/projects", {"name": f"182 transload {short}", "scope": "PROBLEM",
                                                            "market": {"country": "US"}})
        assert status < 300 and isinstance(created, dict) and created.get("projectId"), (status, created)
        project_id = created["projectId"]
        meta["project_id"] = project_id
        print(f"\nspec 182: founder {founder.id}, project {project_id}")
        wire = ss.StoryWire(run.call, project_id)
        with recorder.step("spec 182: the founder's beats told on the wire (the entry's own words)",
                           party="founder") as h:
            told = tell_by_next(wire)
            h.record_wire({"beats": [b["turn"] for b in told]}, {"next": [b.get("next") for b in told]})
        (bundle / "beats.json").write_text(json.dumps(wire.writes, indent=1, default=str), encoding="utf-8")
        confirmed = wire.confirm()
        assert confirmed.get("status") == 200, ("story/confirm", confirmed.get("status"), confirmed.get("body"))
        story = ff.wait_built(wire.story, timeout_s=BUILD_WAIT_S)
        (bundle / "story.json").write_text(json.dumps(story, indent=1, default=str), encoding="utf-8")
        assert (story.get("build") or {}).get("state") == "ready", ("the build", story.get("build"))
        with recorder.step("spec 182: the study locked on the ready page, the questions READY", party="founder",
                           kind="assert") as h:
            lock = fs.lock_project(run.call, project_id, window=fs.recall_window(entry),
                                   press=fs.press_on_the_ready_page(run, project_id), need=PROJECT_PRICE)
            h.record_assert({"locked": True}, lock)
        from evals import three_views_strangers as tvs                     # noqa: PLC0415
        own, tasks, _ = tvs.owner_row_and_tasks(run, project_id)
        links = tvs.make_links(run, project_id, [s.name for s in tsc.STRANGERS])
        (bundle / "links.json").write_text(json.dumps(links, indent=1, default=str), encoding="utf-8")
        before = tsc.snapshot(*read_results(run, project_id, None))
        snapshots.append({"after": "the lock", **before})
        for stranger, link in zip(tsc.STRANGERS, links):
            verdict = tsc.Verdict(stranger.key, stranger.scenario)
            try:
                token = tvs.token_of(link["url"])
                interview = read_link(run, link["url"])
                (bundle / f"interview-{stranger.n}.json").write_text(json.dumps(interview, indent=1, default=str),
                                                                    encoding="utf-8")
                if not link_checks:
                    link_checks = tsc.link_checks(interview)
                answers = tsc.answers_for(stranger, interview, own_label=own, other_tasks=tasks)
                whys = walk_whys(run, token, answers,
                                 tsc.item_of(interview, tsc.PROBLEM_FREQUENCY).get("itemId"))
                body = tsc.response_body(stranger, answers, whys)
                status, refused = tvs.stranger_call(run, "POST", f"/v2/i/{token}/interview/response", body)
                walk = {"stranger": stranger.key, "status": status, "refused": refused, "whys": whys,
                        "frequency_question": tsc.frequency_question(interview), "sent": body}
                walks.append(walk)
                invitation = link.get("invitationId")

                answered_at = time.monotonic()
                lag: dict = {}

                def read():
                    got = read_results(run, project_id, invitation)
                    # what a founder watching the page waits for: the told card counting this stranger
                    if "counted" not in lag and status == 201 and tsc.counted(got[0], got[2], before):
                        lag["counted"] = round(time.monotonic() - answered_at, 1)
                    return (status != 201 or not tsc.settled(*got, before)), got
                got, waited = _poll(read, timeout_s=SETTLE_WAIT_S, every_s=1.0)
                after = tsc.snapshot(*got)
                lags.append({"scenario": stranger.scenario, "counted_s": lag.get("counted"), "settled_s": waited})
                snapshots.append({"after": stranger.key, "waited_s": waited, "count_lag_s": lag.get("counted"),
                                  "still": tsc.settled(*got, before), **after})
                verdict = tsc.judge(stranger, before, after, walk)
                before = after
            except Exception as stopped:  # noqa: BLE001 - one stranger's stop is that scenario's error; the rest walk
                verdict.error = f"{type(stopped).__name__}: {str(stopped)[:600]}"
            verdicts.append(verdict)
            print(f"spec 182: {stranger.scenario}: {'PASS' if verdict.passed else 'FAIL'}")
        insights = insights_leg(run, project_id, bundle)
        me = run.get("/v2/me") or {}
        meta["credits_after"] = me.get("creditsAvailable")
    finally:
        meta["seconds"] = round(time.monotonic() - started)
        (bundle / "snapshots.json").write_text(json.dumps({"meta": meta, "walks": walks, "snapshots": snapshots, "lags": lags},
                                                          indent=1, default=str, ensure_ascii=False), encoding="utf-8")
        (bundle / "report.md").write_text(tsc.report_markdown(meta, verdicts, link_checks, lags), encoding="utf-8")
        print(f"\nreport: {bundle / 'report.md'}")
        context.close()
    failed = [v.scenario for v in verdicts if not v.passed] + [c.what for c in link_checks if not c.ok]
    failed += insights_passed(insights)
    assert len(verdicts) == len(tsc.STRANGERS) and not failed, failed


#: The Insights leg alone on a study already walked (its founder signs in again): `KEEL_182_PROJECT` and
#: `KEEL_182_FOUNDER` (the stub identity's id). Used on 2026-12-06 for run 5's project, walked before the leg was built.
ON_PROJECT = (os.environ.get("KEEL_182_PROJECT") or "").strip()
ON_FOUNDER = (os.environ.get("KEEL_182_FOUNDER") or "").strip()


def test_e2e_182_insights_on_a_walked_project(stack, browser):
    if not (ON_PROJECT and ON_FOUNDER):
        pytest.skip("KEEL_182_PROJECT / KEEL_182_FOUNDER not set: the leg runs inside the whole walk")
    from stack.auth import StubFounder                                     # noqa: PLC0415
    stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    bundle = RUNS_DIR / "182" / f"{stamp}-insights"
    bundle.mkdir(parents=True, exist_ok=False)
    recorder = Recorder(bundle)
    context = browser.new_context()
    try:
        page = context.new_page()
        page.set_default_navigation_timeout(90_000)
        founder = StubFounder(id=ON_FOUNDER, sub=f"cell-{ON_FOUNDER}", email=f"{ON_FOUNDER}@{PAID_DOMAIN}",
                              name=ON_FOUNDER)
        Auth(page, recorder, stack.web_base_url).sign_in(founder)
        run = fs.FilmRun(stack=stack, browser=browser, recorder=recorder, context=context, page=page, stamp="ins")
        out = insights_leg(run, ON_PROJECT, bundle)
        print(f"\ninsights: {bundle / 'insights.md'}")
    finally:
        context.close()
    failed = insights_passed(out)
    assert not failed, failed
