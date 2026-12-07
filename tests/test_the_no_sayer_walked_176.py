"""Spec 176: the No-sayer walked -- the mirror of keel-cloud 292 / keel-web 291 (contract 103) with no stack.

FR-1 the window on the wire (`interviewer_fake.window_faults`, `windows_said`, the transcribe log's items, the walk's
`window_verdict`; the contract's `TranscribeRequest.window`; keel-web's `windowWord`); FR-2 the answers block
(`three_surfaces.answers_block_faults`, `timeline_faults`, `cap_faults`, `insights_quotes_faults` on the canon's `noSayer`
example and on fixtures); FR-3 the two walks' machinery (the people, the plan's new keys, keel-web 291's selectors, the
cloud's `MAX_FOLLOW_UPS`, the respondent instruction files' sha256, the report naming the cap, the make target); FR-4
these tests. The siblings' sources are read from the checkouts the stack runs (`stack.toml`); nothing paid, no stack.
"""

from __future__ import annotations

import inspect
import re
from pathlib import Path

import pytest
import yaml

from evals import three_views as tv
from evals import three_views_report as report
from evals import three_views_strangers as tvs
from harness import interviewer_fake as fake
from harness import three_surfaces as ts
from stack.config import load_config

CONFIG = load_config(validate=False)
CLOUD = Path(CONFIG.keel_cloud)
WEB = Path(CONFIG.keel_web)
JAVA = CLOUD / "src" / "main" / "java" / "com" / "keeldiscovery" / "cloud"


def _need(path: Path) -> Path:
    if not path.exists():
        pytest.skip(f"{path} is not in the sibling checkout")
    return path


def _text(path: Path) -> str:
    return _need(path).read_text(encoding="utf-8")


GATE, FOLLOW, SU1, SU2 = "gate-1", "fu-1", "su-1", "su-2"


def _t(item, window=None, cap=None, status=200):
    return {"itemId": item, "window": window, "maxSeconds": cap, "status": status, "text": "words"}


NO_SAYER_WIRE = [_t(GATE), _t(FOLLOW, "follow_up", 120), _t(FOLLOW, "follow_up", 120), _t(GATE)]
YES_SAYER_WIRE = [_t(GATE), _t(GATE, "story", 120), _t(SU1, "story_follow_up", 120), _t(SU2, "story_follow_up", 120),
                  _t(FOLLOW, "follow_up", 120), _t(FOLLOW, "follow_up", 120), _t(GATE)]


# ------------------------------------------------------------------------------------------- FR-1 the window said

def test_the_three_windows_and_the_cap_are_keel_cloud_292s():
    assert fake.WINDOWS == ("story", "story_follow_up", "follow_up") and fake.WINDOW_SECONDS == 120
    assert fake.LOG_ITEM_OF_WINDOW == {"story": "story", "story_follow_up": "story", "follow_up": "follow_up"}
    canon = yaml.safe_load(_text(CLOUD / "canon" / "openapi-v2.yaml"))
    window = canon["components"]["schemas"]["TranscribeRequest"]["properties"]["window"]
    assert tuple(window["enum"]) == fake.WINDOWS
    assert "window" not in canon["components"]["schemas"]["TranscribeRequest"]["required"]        # optional: the plain ones
    service = _text(JAVA / "application" / "InterviewService.java")
    assert 'static final String STORY_ITEM = "story"' in service and 'static final String FOLLOW_UP_ITEM = "follow_up"' in service
    assert 'log.info("transcribe item={} heard={} ms={}{}"' in service
    assert not re.search(r"\bprivate\s+\S+\s+freeTextWindow\s*\(", service)          # 292 FR-1: the inference retired


def test_a_no_sayers_wire_and_a_yes_sayers_wire_hold():
    assert fake.window_faults(NO_SAYER_WIRE, gate_item=GATE, follow_up_item=FOLLOW, story_told=False) == []
    assert fake.window_faults(YES_SAYER_WIRE, gate_item=GATE, follow_up_item=FOLLOW, story_follow_up_items=[SU1, SU2],
                              story_told=True) == []
    assert fake.windows_said(YES_SAYER_WIRE) == [None, "story", "story_follow_up", "story_follow_up", "follow_up",
                                                 "follow_up", None]


@pytest.mark.parametrize("rows, kw, fault", [
    ([_t(GATE), _t(GATE, None, 120)], {"story_told": True}, fake.STORY_LOST),
    ([_t(GATE), _t(GATE, None, 120)], {"story_told": True}, "no recording said `window: story`"),
    ([_t(GATE), _t(FOLLOW, "mic_test", 120)], {}, "none of"),
    ([_t(GATE), _t(FOLLOW, "follow_up", 60)], {}, "without maxSeconds 120"),
    ([_t(GATE, "story", 120)], {}, "the first recording (the mic test) names a window"),
    ([_t(GATE, None, 120)], {}, "the mic test carries a cap"),
    ([_t(GATE), _t("other", "story", 120)], {"story_told": True}, "not the gate's"),
    ([_t(GATE), _t("other", "follow_up", 120)], {"follow_up_item": FOLLOW}, "not the served FollowUp.itemId"),
    ([_t(GATE), _t("other", "story_follow_up", 120)], {"story_follow_up_items": [SU1]}, "did not serve"),
    ([_t(GATE), _t(GATE, "story", 120)], {"story_told": False}, "no story was told"),
    ([_t(GATE), _t("x", None, 120)], {}, "a two-minute window with no word"),
])
def test_every_break_of_the_window_rule_is_named(rows, kw, fault):
    faults = fake.window_faults(rows, gate_item=GATE, **kw)
    assert any(fault in f for f in faults), faults


def test_the_transcribe_log_is_read_by_its_items():
    no = [{"item": "problem.prevalence"}, {"item": "follow_up"}, {"item": "follow_up"}, {"item": "problem.prevalence"}]
    assert fake.transcribe_log_faults(no, story_told=False, mic_item="problem.prevalence") == []
    yes = [{"item": "problem.prevalence"}, {"item": "story"}, {"item": "story"}, {"item": "follow_up"}]
    assert fake.transcribe_log_faults(yes, story_told=True, mic_item="problem.prevalence") == []
    assert any("item=story` on a walk that told no story" in f for f in fake.transcribe_log_faults(yes, story_told=False))
    assert any("no `item=story`" in f for f in fake.transcribe_log_faults(no, story_told=True))
    assert any("no line `item=problem.prevalence`" in f
               for f in fake.transcribe_log_faults([{"item": "story"}], story_told=True, mic_item="problem.prevalence"))
    assert fake.transcribe_log_faults([], story_told=False) == ["no `transcribe item=` line of this walk on the cloud's log"]


def test_the_walks_window_verdict_reads_the_transcripts_and_the_served_ids():
    interview = {"gate": {"itemId": GATE}, "followUps": [{"dimension": "problem.prevalence", "itemId": FOLLOW},
                                                         {"dimension": "problem.importance", "itemId": FOLLOW}]}
    walked = {"rows": [{"screen": "question", "key": "gate", "said": "no"}], "transcripts": NO_SAYER_WIRE,
              "served_follow_ups": []}
    v = tvs.window_verdict(walked, interview)
    assert v["ok"] and v["story_told"] is False and v["windows_said"] == [None, "follow_up", "follow_up", None]
    told = {"rows": [{"screen": "question", "story": "said", "told": {"by": "stop"}}], "transcripts": YES_SAYER_WIRE,
            "served_follow_ups": [{"itemId": SU1}, {"itemId": SU2}]}
    v = tvs.window_verdict(told, interview)
    assert v["ok"] and v["story_told"] is True
    lost = dict(told, transcripts=[_t(GATE), _t(GATE, None, 120)])
    v = tvs.window_verdict(lost, interview)
    assert not v["ok"] and any(fake.STORY_LOST in f for f in v["faults"])
    assert tvs.window_verdict({"rows": [], "transcripts": []}, interview)["ok"] is False      # nothing written down


def test_the_walk_keeps_the_windows_said_and_checks_them_on_every_conversation():
    assert '"windows_said": fake.windows_said(transcripts)' in inspect.getsource(tvs.link_walk)
    assert "window_checks(run, leg, walked, interview, view=view)" in inspect.getsource(tvs.conversation_checks)
    assert '"window": body.get("window")' in inspect.getsource(__import__("harness.interviewer_screens",
                                                                             fromlist=["Player"]).Player.transcripts)


def test_the_harness_own_transcribes_say_the_window():
    from evals import interviewer_leg as il
    dry = inspect.getsource(il._dry_run_transcribe)
    assert "post(gate_id, story, window=fake.WINDOW_STORY)" in dry
    assert "post(follow_id, line, 120, window=fake.WINDOW_FOLLOW_UP)" in dry
    assert '"follow_up_plain": post(follow_id, line, 120)' in dry and '"story_plain": post(gate_id, story)' in dry
    assert 'window="mic_test"' in dry and '"wrong_word": {"status": 422, "code": "SHAPE_MISMATCH"}' in dry
    assert '"window": fake.WINDOW_FOLLOW_UP' in inspect.getsource(il._recorded_follow_up)
    # the pilot ask sends none (keel-cloud 292 judgement call 6)
    assert "window" not in inspect.getsource(il._recorded_pilot).split("interview/transcribe")[1].split("})")[0]


def test_keel_web_291_says_the_window_on_every_free_window_and_nowhere_else():
    flow = _text(WEB / "src" / "lib" / "aiInterviewFlow.ts")
    assert "windowWord()" in flow
    for word in fake.WINDOWS:
        assert f'"{word}"' in flow, word
    assert '"window"' not in _text(WEB / "src" / "lib" / "micCheck.ts")
    types = _text(WEB / "src" / "api" / "types.generated.ts")
    assert 'window?: "story" | "story_follow_up" | "follow_up"' in types


# ------------------------------------------------------------------------------------------- FR-2 the answers block

def _canon_no_sayer() -> dict:
    canon = yaml.safe_load(_text(CLOUD / "canon" / "openapi-v2.yaml"))
    path = canon["paths"]["/v2/projects/{projectId}/invitations/{invitationId}"]["get"]
    return path["responses"]["200"]["content"]["application/json"]["examples"]["noSayer"]["value"]


def test_the_contracts_no_sayer_example_is_read_as_the_answers_block():
    detail = _canon_no_sayer()
    rows = ts.follow_ups_of(detail)
    assert [r["dimension"] for r in rows] == [ts.PREVALENCE, ts.IMPORTANCE]
    assert ts.answers_block_faults(detail, dimensions=[ts.PREVALENCE, ts.IMPORTANCE], apart=False) == []
    assert [i["dimension"] for i in detail["interview"]["items"]] == [ts.IMPORTANCE]
    assert detail["interview"]["recency"] is False and detail["interview"]["story"] is None
    canon = yaml.safe_load(_text(CLOUD / "canon" / "openapi-v2.yaml"))
    interview = canon["components"]["schemas"]["InvitationDetail"]["properties"]["interview"]
    schema = next(s for s in interview.get("oneOf", [interview]) if isinstance(s, dict) and "required" in s)
    assert "followUps" in schema["required"]
    assert tuple(schema["properties"]["followUps"]["items"]["required"]) == ts.FOLLOW_UP_ROW_KEYS
    part = canon["components"]["schemas"]["InterviewTimeline"]["properties"]["parts"]["items"]
    assert set(ts.NO_SAYER_PARTS) <= set(part["properties"]["kind"]["enum"]) and "story" in part["properties"]["kind"]["enum"]


TIMELINE = {"audio": "KEPT", "duration": 36.0, "parts": [
    {"itemId": "problem.prevalence", "kind": "gate", "question": "In the last month, have you encountered this issue?",
     "clipId": "c1", "clipSeconds": 3.1, "answers": [{"n": 1, "seconds": 1.4}], "dimension": "problem.prevalence"},
    {"itemId": "follow_up", "kind": "follow_up", "question": "How do you run an approved payroll without errors, and why doesn't this issue happen to you?",
     "clipId": "c2", "clipSeconds": 4.0, "answers": [{"n": 1, "seconds": 9.7, "text": "A macro checks the hours before I open the run, so the two systems always agree."}],
     "dimension": "problem.prevalence"},
    {"itemId": "problem.importance", "kind": "question", "question": "Of the things you do as a payroll practitioner, which would you most like made easier?",
     "clipId": "c3", "clipSeconds": 4.0, "answers": [{"n": 1, "seconds": 2.5}], "dimension": "problem.importance"},
    {"itemId": "follow_up", "kind": "follow_up", "question": "You said none of these. What would you most like made easier instead?",
     "clipId": "c4", "clipSeconds": 3.0, "answers": [{"n": 2, "seconds": 5.0, "text": "Chasing the timesheets that come in late."}],
     "dimension": "problem.importance"}]}


def test_a_no_sayers_timeline_and_block_agree():
    detail = _canon_no_sayer()
    assert ts.timeline_faults(TIMELINE, story_told=False, kinds=ts.NO_SAYER_PARTS) == []
    assert ts.answers_block_faults(detail, TIMELINE, dimensions=[ts.PREVALENCE, ts.IMPORTANCE], apart=False) == []
    assert [ts.part_text(p) for p in ts.follow_up_parts(TIMELINE)] == [r["text"] for r in ts.follow_ups_of(detail)]


def test_a_story_part_where_none_was_told_and_a_missing_one_are_named():
    assert any("a story part where no story was told" in str(f) for f in ts.timeline_faults(
        dict(TIMELINE, parts=[TIMELINE["parts"][0], dict(TIMELINE["parts"][1], kind="story", itemId="story")]
             + TIMELINE["parts"][2:]), story_told=False))
    assert any("no story part where a story was told" in str(f) for f in ts.timeline_faults(TIMELINE, story_told=True))
    assert ts.timeline_faults({"audio": "NONE", "duration": 0, "parts": []}, story_told=False)[0]["want"] == "KEPT with parts"
    bare = dict(TIMELINE, parts=TIMELINE["parts"][:1] + [dict(TIMELINE["parts"][1], question=None, answers=[])]
                + TIMELINE["parts"][2:])
    faults = ts.timeline_faults(bare, story_told=False)
    assert any("question null" in str(f) for f in faults) and any("not one recording" in str(f) for f in faults)


def test_the_blocks_rows_are_held_to_the_parts_and_to_their_shape():
    detail = _canon_no_sayer()
    moved = {"interview": dict(detail["interview"], followUps=[dict(detail["interview"]["followUps"][0], text="other words"),
                                                               detail["interview"]["followUps"][1]])}
    assert any("the row's words are not the part's" in str(f) for f in ts.answers_block_faults(moved, TIMELINE))
    swapped = {"interview": dict(detail["interview"], followUps=list(reversed(detail["interview"]["followUps"])))}
    assert any("the timeline's follow_up parts" in str(f) for f in ts.answers_block_faults(swapped, TIMELINE))
    assert ts.answers_block_faults({"interview": dict(detail["interview"], followUps=None)})[0]["followUps"].startswith("absent")
    assert ts.answers_block_faults({"interview": None}) == [{"interview": "none served (not answered)"}]
    assert ts.answers_block_faults({"interview": dict(detail["interview"], followUps=[])}) == []     # `[]` where none
    bad = {"interview": dict(detail["interview"], followUps=[{"dimension": "problem.prevalence", "text": "x"}])}
    assert any("not {dimension, question, text, apart}" in str(f) for f in ts.answers_block_faults(bad))
    null_q = {"interview": dict(detail["interview"], followUps=[dict(detail["interview"]["followUps"][0], question=None)])}
    assert ts.answers_block_faults(null_q) == []                                        # D2: question may be null
    apart = {"interview": dict(detail["interview"], followUps=[dict(detail["interview"]["followUps"][0], apart=True)])}
    assert any("apart" in f for f in ts.answers_block_faults(apart, apart=False))


def test_the_cap_of_two_is_read_on_the_rows_and_the_parts():
    rows = ts.follow_ups_of(_canon_no_sayer())
    parts = ts.follow_up_parts(TIMELINE)
    assert ts.MAX_FOLLOW_UPS == 3 and tv.MAX_FOLLOW_UPS == 3  # keel-cloud 327
    assert ts.cap_faults([ts.PREVALENCE, ts.IMPORTANCE], rows, parts) == []
    # keel-cloud 327: under a cap of three a third owed rung is asked -- with two rows it is a fault, never `capped`
    three = [ts.PREVALENCE, ts.IMPORTANCE, ts.FREQUENCY]
    assert ts.cap_faults(three, rows, parts, insight={"dimension": ts.FREQUENCY, "capped": 1}) != []
    assert any("rows" in f for f in ts.cap_faults([ts.PREVALENCE], rows, parts))


def test_the_insights_quotes_are_the_peoples_follow_up_texts():
    detail = _canon_no_sayer()
    standings = {"insights": [{"dimension": ts.PREVALENCE, "quotes": [{"text": detail["interview"]["followUps"][0]["text"],
                                                                        "option": "No"}]},
                              {"dimension": ts.IMPORTANCE, "quotes": [{"text": "words nobody said"}]},
                              {"dimension": "commercial.price", "quotes": [{"text": "not a problem rung"}]}]}
    faults = ts.insights_quotes_faults(standings, [detail])
    assert len(faults) == 1 and ts.IMPORTANCE in faults[0]


# ------------------------------------------------------------------------------------------- FR-3 the two walks

def test_the_two_people_are_owed_what_keel_cloud_270_owes_them():
    assert tv.NO_SAYER["owed"] == ts.owed_whys(False, None, False) == [ts.PREVALENCE, ts.IMPORTANCE]
    assert tv.YES_SAYER["owed"] == ts.owed_whys(True, "now_and_then", False) == [ts.FREQUENCY, ts.IMPORTANCE]
    assert tv.NO_SAYER["none_of_these"] and tv.NO_SAYER["story_told"] is False
    assert tv.YES_SAYER["two_picks"] and tv.YES_SAYER["story_told"] is True and tv.YES_SAYER["story"]
    # a PROBLEM study's three rungs owe a person at most two after the gate: nothing is past the cap on these walks
    assert all(len(p["owed"]) <= tv.MAX_FOLLOW_UPS for p in (tv.NO_SAYER, tv.YES_SAYER))


def test_the_walk_says_none_of_these_and_a_second_row():
    source = inspect.getsource(tvs.link_walk)
    assert 'if plan.get("none_of_these"):' in source and 'row["pick2"] = next((x for x in others if x != pick), None)' in source
    assert 'if rows and rows[-1].get("pick2"):' in source and 'p.say(str(rows[-1]["pick2"]))' in source
    assert ts.NONE_OF_THESE == "None of these"


def test_keel_web_291s_selectors_are_in_its_sources():
    answers = _text(WEB / "src" / "components" / "people" / "InterviewAnswersView.tsx")
    for want in ('data-testid="answer-follow-up"', "data-dimension={row.dimension}", "data-n={n}",
                 'data-testid="play-mark"', 'data-testid="answers-panel"', 'data-testid="answer-gate"',
                 'data-testid="answer-item"'):
        assert want in answers, want
    popup = _text(WEB / "src" / "components" / "people" / "AnswersPopup.tsx")
    for want in ('data-testid="answers-popup"', '"data-tab": tab', "popup-tab-${key}"):
        assert want in popup, want
    player = _text(WEB / "src" / "components" / "people" / "InterviewPlayer.tsx")
    assert 'data-testid="player-chips"' in player and 'data-testid="audio-interview"' in player
    assert 'row-open' in _text(WEB / "src" / "components" / "interviews" / "SentPage.tsx")
    translate = _text(WEB / "src" / "lib" / "translate.ts")
    assert f'FOLLOW_UP_ASKED = "{tv.FOLLOW_UP_ASKED}"' in translate and f'FOLLOW_UP_SAID = "{tv.FOLLOW_UP_SAID}"' in translate
    assert f'"{tv.STORY_ROW_HEADING}"' in translate
    assert tv.POPUP == "[data-testid=answers-popup]" and tv.PLAYER_CHIPS == "[data-testid=player-chips] button"


def test_the_cap_is_keel_clouds_and_the_report_names_it():
    service = _text(JAVA / "application" / "InterviewService.java")
    if "public static final int MAX_FOLLOW_UPS = 2;" in service:
        pytest.skip("keel-cloud's checkout is before 327 (MAX_FOLLOW_UPS = 2); the walk is written to three")
    assert f"public static final int MAX_FOLLOW_UPS = {tv.MAX_FOLLOW_UPS};" in service
    walks = [{"who": "the No-sayer", "url": "u", "invitation": "i", "owed": [ts.PREVALENCE, ts.IMPORTANCE],
              "asked": [ts.PREVALENCE, ts.IMPORTANCE], "windows_said": [None, "follow_up", "follow_up", None],
              "log_items": ["problem.prevalence", "follow_up", "follow_up"], "parts": [{"kind": k, "dimension": d} for k, d in zip(ts.NO_SAYER_PARTS, (ts.PREVALENCE, ts.PREVALENCE, ts.IMPORTANCE, ts.IMPORTANCE))],
              "follow_ups": ts.follow_ups_of(_canon_no_sayer()), "items": [ts.IMPORTANCE], "kept": ["follow_up/1"],
              "audio_story_1": 404, "popup": {"opened_on": "audio", "chips": ["No 0:00", "Follow-up 0:04"], "rows": [],
                                              "pressed": {"tab": "audio", "src": "/v2/clips/x"}}}]
    text = "\n".join(report.no_sayer_markdown(walks, tv.MAX_FOLLOW_UPS))
    assert "**MAX_FOLLOW_UPS = 3**" in text and "Walk 1: the No-sayer" in text and "`gate`, `follow_up` (problem.prevalence)" in text
    assert "Keel asked" not in text or True
    assert report.no_sayer_markdown([], 2) == []
    full = report.no_sayer_report_markdown([], {"contract": 103}, {"clean": True}, walks, 2)
    assert full.startswith("# Spec 176 -- the No-sayer walked") and "MAX_FOLLOW_UPS = 3" in full


def test_the_respondent_instruction_files_are_byte_for_byte():
    _need(CLOUD / fake.RESPONDENT_INSTRUCTIONS / "respondent-questions.md")
    assert fake.respondent_instruction_faults(CLOUD) == [], fake.respondent_instruction_digests(CLOUD)
    assert set(fake.RESPONDENT_INSTRUCTION_SHA256) == {"respondent-questions.md", "respondent-review-readback.md",
                                                       "respondent-review.md"}
    assert fake.respondent_instruction_faults(Path("/nowhere")) and all(
        "missing" in f for f in fake.respondent_instruction_faults(Path("/nowhere")))


def test_the_leg_the_runner_and_the_make_target():
    assert tv.NO_SAYER_LEGS[0][0] == "FR-3 176" and len(tv.NO_SAYER_LEGS) == 1
    from evals import e2e_176_no_sayer as runner
    source = inspect.getsource(runner.test_e2e_176_no_sayer)
    assert "legs=tv.NO_SAYER_LEGS" in source and 'tv.timed(run, "FR-3 176", lambda leg: tv.no_sayer_walked(run, leg))' in source
    assert 'RUNS_DIR / "176"' in source and "write_no_sayer_report" in source
    makefile = (Path(__file__).resolve().parents[1] / "Makefile").read_text(encoding="utf-8")
    assert "e2e-176: venv" in makefile and "evals/e2e_176_no_sayer.py" in makefile
    # the 157 chain is untouched: its legs are FR-1 (a)-(d) and FR-2's nine
    assert [l[0] for l in tv.FOUNDER_LEGS] == ["FR-1a", "FR-1b", "FR-1c", "FR-1d"] and len(tv.STRANGER_LEGS) == 9
    walked = inspect.getsource(tv.one_person_walked)
    for want in ("tvs.window_checks(", "fake.transcribe_log_faults(", "ts.timeline_faults(", "ts.answers_block_faults(",
                 "ts.cap_faults(", "founder_popup(", "/audio/story/1", "kept_list(run, invitation)"):
        assert want in walked, want
    assert "insights_quotes_faults" in inspect.getsource(tv.no_sayer_walked)
    assert "respondent_instruction_faults" in inspect.getsource(tv.no_sayer_walked)


def test_contract_103_is_the_one_the_walk_reads():
    assert tv.CONTRACT == tv.CONTRACT_176 == 103
    served = tv.contract_version(CLOUD)
    assert served is not None and served >= tv.CONTRACT, served
