"""The home page's demo study, told again on today's build: ONE Transload PROBLEM study on the twin for the slug `docstudy`
(`GET /v2/demo/docstudy/interview`, keel-cloud 294), under a founder named **Sam Lee** at `docstudy-demo.example` (outside
`fake-for`, so the film's pictures and voice are the vendor's, as a real founder's are).

The same path as `make e2e-182` (spec 182), without the strangers: the founder registered on the stub and signed up
through `/signup` (Keel's door), the project made on the wire, the seven beats of `told_scenarios.FOUNDER_BEATS` told as
the page sends them, then -- BEFORE the boxes' yes, so a study that lost a limitation costs no film -- the board's
limitations read: beat 4 names four, and the reader is known to drop one (spec 182 run 7). A study short of the four is
left unconfirmed and unlocked, and a second is told (at most `MAX_STUDIES`). The kept study is confirmed, its film built,
locked on the ready page with the entry's window (5 working days) and its questions READY; then the founder's own dry run
of the study's one kind (`GET interviewer/try/{roleId}`, nothing stored) is read -- the interview the demo slug serves.

`test_demo_docstudy_resume` takes up a study already told (`KEEL_DEMO_PROJECT`, its founder `KEEL_DEMO_FOUNDER` = the
stub identity's id, signed in again) and, given `KEEL_DEMO_ADD_LIMIT`, adds the dropped limitation the way a founder does
on the board before the yes (`POST story/correct` with `box: limits`, keel-cloud 279), then finishes it as above.

It spends money (Keel's own AI on the twin: the story, the film's pictures, the clips, the questions) and writes one
founder and one or two projects; it adds no answers and deletes nothing. Never in `make eval` (no `test_*.py`); it runs
only with `KEEL_DEMO_SEED=1`:

    KEEL_DEMO_SEED=1 KEEL_EVAL_PROFILE=remote .venv/bin/python -m pytest evals/demo_docstudy_seed.py -q -s -p no:cacheprovider

Writes `runs/demo-docstudy/<stamp>/` (beats, story, the dry run, summary.json). The slug itself (Parameter Store
`/keel/staging/demo-slugs`) is never written here.
"""

from __future__ import annotations

import json
import os
import re
import time

import pytest

from evals.e2e_182_told_scenarios import BUILD_WAIT_S, PROJECT_PRICE, _entry, tell_by_next
from harness import film_frames as ff
from harness import film_strangers as fs
from harness import story_screens as ss
from harness.browser import Auth
from harness.evidence import RUNS_DIR, write_versions
from harness.steps import Recorder
from stack import remote
from stack.auth import StubFounder

pytestmark = [pytest.mark.live,
              pytest.mark.skipif(os.environ.get("KEEL_DEMO_SEED") != "1",
                                 reason="KEEL_DEMO_SEED=1 not set: the demo study is made only on purpose")]

NAME = "Sam Lee"
DOMAIN = "docstudy-demo.example"
PROJECT_NAME = "Dock billing · demo"
MAX_STUDIES = 2
#: Beat 4's four limitations, each found on the board by one of its stems.
FOUR_LIMITS: dict[str, tuple[str, ...]] = {
    "only a sample measured": ("sample", "one pallet in ten", "one in ten"),
    "billed off the paperwork, shippers round down": ("paperwork", "round down", "declared", "bill of lading"),
    "a forklift haul to the station and back": ("forklift", "haul", "across the dock"),
    "on a busy night the crew stops sending freight": ("busy night", "stops sending", "stop sending", "at all"),
}

RESUME_PROJECT = (os.environ.get("KEEL_DEMO_PROJECT") or "").strip()
RESUME_FOUNDER = (os.environ.get("KEEL_DEMO_FOUNDER") or "").strip()
ADD_LIMIT = (os.environ.get("KEEL_DEMO_ADD_LIMIT") or "").strip()


def _bare(text) -> str:
    return " ".join(re.sub(r"[^a-z0-9' ]+", " ", str(text or "").lower()).split())


def limits_missing(rows: list[str]) -> list[str]:
    """The beat-4 limitations no board row holds (by stem)."""
    text = [_bare(r) for r in rows or []]
    return [name for name, stems in FOUR_LIMITS.items()
            if not any(_bare(s) in row for s in stems for row in text)]


def _dump(bundle, name: str, value) -> None:
    (bundle / name).write_text(json.dumps(value, indent=1, default=str, ensure_ascii=False), encoding="utf-8")


def _open(stack, browser, kind: str):
    stamp = time.strftime("%Y%m%dT%H%M%SZ", time.gmtime())
    bundle = RUNS_DIR / "demo-docstudy" / f"{stamp}{kind}"
    bundle.mkdir(parents=True, exist_ok=False)
    write_versions(bundle, stack)
    recorder = Recorder(bundle)
    context = browser.new_context()
    page = context.new_page()
    page.set_default_navigation_timeout(90_000)
    return stamp, bundle, recorder, context, page


def finish(run, stack, project_id: str, wire, bundle, summary: dict) -> None:
    """The boxes' yes, the film built, the lock on the ready page, the questions READY, the founder's dry run read."""
    summary["project_id"] = project_id
    confirmed = wire.confirm()
    assert confirmed.get("status") == 200, ("story/confirm", confirmed.get("status"), confirmed.get("body"))
    story = ff.wait_built(wire.story, timeout_s=BUILD_WAIT_S)
    _dump(bundle, "story-built.json", story)
    assert (story.get("build") or {}).get("state") == "ready", ("the build", story.get("build"))
    summary["lock"] = fs.lock_project(run.call, project_id, window=fs.recall_window(_entry(stack)),
                                      press=fs.press_on_the_ready_page(run, project_id), need=PROJECT_PRICE)
    _dump(bundle, "story.json", wire.story())
    kinds = run.get(f"/v2/projects/{project_id}/interviewer") or []
    _dump(bundle, "interviewer.json", kinds)
    kinds = kinds if isinstance(kinds, list) else []
    summary["roles"] = [{k: x.get(k) for k in ("roleId", "roleLabel", "kind", "status")} for x in kinds]
    summary["try"] = {}
    for role in [k.get("roleId") for k in kinds if k.get("roleId")]:
        deadline = time.monotonic() + 300
        while True:
            status, tried = run.call("GET", f"/v2/projects/{project_id}/interviewer/try/{role}", None)
            if status == 200 or time.monotonic() > deadline:
                break
            time.sleep(5)
        _dump(bundle, f"try-{role}.json", tried)
        summary["try"][role] = status
    for path in ("overview", "review/PROBLEM"):
        _dump(bundle, f"{path.replace('/', '-')}.json", run.get(f"/v2/projects/{project_id}/{path}"))
    summary["credits_after"] = (run.get("/v2/me") or {}).get("creditsAvailable")


def test_demo_docstudy_seed(stack, browser):
    if RESUME_PROJECT:
        pytest.skip("KEEL_DEMO_PROJECT set: the resume takes up that study")
    stamp, bundle, recorder, context, page = _open(stack, browser, "")
    summary: dict = {"started": stamp, "web_url": stack.web_base_url, "studies": []}
    try:
        ident = f"demo-docstudy-{stamp}-{os.urandom(2).hex()}"
        founder = remote.register_cell_identity(stack, f"demo docstudy · {stamp[:8]}", name=NAME, id=ident,
                                                email=f"{ident}@{DOMAIN}")
        Auth(page, recorder, stack.web_base_url).sign_up(founder)
        run = fs.FilmRun(stack=stack, browser=browser, recorder=recorder, context=context, page=page, stamp=stamp[9:15])
        me = run.get("/v2/me") or {}
        summary["founder"] = {"identity": founder.id, "email": founder.email,
                              **{k: me.get(k) for k in ("id", "name", "aiPath", "creditsAvailable")}}
        _dump(bundle, "me.json", me)
        assert me.get("aiPath") == "KEEL", me
        kept = None
        for n in range(1, MAX_STUDIES + 1):
            status, created = run.call("POST", "/v2/projects", {"name": PROJECT_NAME, "scope": "PROBLEM",
                                                                "market": {"country": "US"}})
            assert status < 300 and isinstance(created, dict) and created.get("projectId"), (status, created)
            project_id = created["projectId"]
            wire = ss.StoryWire(run.call, project_id)
            told = tell_by_next(wire)
            story = wire.story()
            missing = limits_missing(story.get("limits") or [])
            _dump(bundle, f"beats-{n}.json", wire.writes)
            summary["studies"].append({"n": n, "project_id": project_id, "beats": [b["turn"] for b in told],
                                       "limits": story.get("limits"), "missing": missing})
            print(f"\ndemo seed: study {n} {project_id} limits {story.get('limits')} missing {missing}")
            if not missing:
                kept = (project_id, wire)
                break
        assert kept, f"every study dropped a limitation: {summary['studies']}"
        finish(run, stack, kept[0], kept[1], bundle, summary)
    finally:
        _dump(bundle, "summary.json", summary)
        print(f"\nsummary: {bundle / 'summary.json'}")
        context.close()
    assert summary.get("try") and all(s == 200 for s in summary["try"].values()), summary.get("try")


@pytest.mark.skipif(not (RESUME_PROJECT and RESUME_FOUNDER), reason="KEEL_DEMO_PROJECT / KEEL_DEMO_FOUNDER not set")
def test_demo_docstudy_resume(stack, browser):
    stamp, bundle, recorder, context, page = _open(stack, browser, "-resume")
    summary: dict = {"started": stamp, "resumed": RESUME_PROJECT, "founder": RESUME_FOUNDER}
    try:
        founder = StubFounder(id=RESUME_FOUNDER, sub=f"cell-{RESUME_FOUNDER}", email=f"{RESUME_FOUNDER}@{DOMAIN}",
                              name=NAME)
        Auth(page, recorder, stack.web_base_url).sign_in(founder)
        run = fs.FilmRun(stack=stack, browser=browser, recorder=recorder, context=context, page=page, stamp=stamp[9:15])
        me = run.get("/v2/me") or {}
        summary["me"] = {k: me.get(k) for k in ("id", "name", "aiPath", "creditsAvailable")}
        assert me.get("name") == NAME, summary["me"]
        wire = ss.StoryWire(run.call, RESUME_PROJECT)
        before = wire.story()
        summary["limits_before"] = before.get("limits")
        if ADD_LIMIT and limits_missing(before.get("limits") or []):
            corrected = wire._w("POST", "story/correct", {"text": ADD_LIMIT, "box": "limits"})
            summary["correct"] = {"status": corrected.get("status"),
                                  **{k: (corrected.get("body") or {}).get(k)
                                     for k in ("changed", "kind", "row", "readback", "code", "message")}}
            assert corrected.get("status") == 200, summary["correct"]
        story = wire.story()
        summary["limits"] = story.get("limits")
        summary["missing"] = limits_missing(story.get("limits") or [])
        print(f"\ndemo resume: limits {summary['limits']} missing {summary['missing']}")
        assert not summary["missing"], summary
        _dump(bundle, "writes.json", wire.writes)
        finish(run, stack, RESUME_PROJECT, wire, bundle, summary)
    finally:
        _dump(bundle, "summary.json", summary)
        print(f"\nsummary: {bundle / 'summary.json'}")
        context.close()
    assert summary.get("try") and all(s == 200 for s in summary["try"].values()), summary.get("try")
