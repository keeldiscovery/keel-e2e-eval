"""Spec 174: the walker speaks the stranger's conversation -- keel-cloud 287 (contract 98: the one opening, the story
prompt, the story's follow-ups, the mark) and keel-web 283 as built (the record control's stop on every free answer, the
follow-ups one window each, the film's corner and no Begin, the changed words).

FR-1 the fake interviewer's words against keel-cloud's source; FR-2 the walk on a fake 283 player (the story by the
stop, each follow-up answered and stopped, the transcribe replies kept) and on a number's window; FR-3 the plan's faults
and the conversation verdict, the film that goes on by itself; FR-4 the dry run serves none; FR-6 keel-web 283's words.
Fixtures, fake pages and the siblings' sources only (FR-5): nothing paid, no stack.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright

from evals import interviewer_leg as il
from evals import interviewer_marks as marks
from evals import three_views_strangers as tvs
from harness import film_strangers as fs
from harness import interviewer_fake as fake
from harness import interviewer_screens as ivs
from harness import solution_surfaces as sol
from harness.steps import Recorder
from stack.config import load_config

CONFIG = load_config(validate=False)
CLOUD = Path(CONFIG.keel_cloud)
WEB = Path(CONFIG.keel_web)
JAVA = CLOUD / "src" / "main" / "java" / "com" / "keeldiscovery" / "cloud"
BASE = "http://conversation.test"


def _need(path: Path) -> Path:
    if not path.exists():
        pytest.skip(f"no {path}")
    return path


def _java(rel: str) -> str:
    return re.sub(r'"\s*\+\s*"', "", _need(JAVA / rel).read_text(encoding="utf-8"))


def _web(rel: str) -> str:
    return _need(WEB / rel).read_text(encoding="utf-8")


def _const(source: str, name: str) -> str | None:
    m = re.search(rf"\b{name} =\s*\"((?:[^\"\\]|\\.)*)\";", source)
    return m.group(1).replace('\\"', '"') if m else None


# ------------------------------------------------------------------------------------------- FR-1 the fake's words

def test_the_one_opening_and_the_mark_are_keel_cloud_287s():
    composer = _java("application/interviewer/PassageComposer.java")
    for name in ("INTRODUCED", "EXPLORING", "WHAT_HAPPENS", "HOW_TO_ANSWER", "STORY_WAY", "STORY_LIMIT", "STORY_COST",
                 "ANYTHING_ELSE"):
        assert _const(composer, name) == getattr(fake, name), name
    assert "return join(INTRODUCED, founder(first) + EXPLORING, WHAT_HAPPENS, HOW_TO_ANSWER);" in composer
    assert _const(_java("application/interviewer/InterviewerPlayer.java"), "MARK") == fake.MARK == ivs.MARK
    assert _const(_java("domain/vectors/SpokenCap.java"), "STORY_ASK") == fake.STORY_ASK
    assert sol.INTRODUCED == fake.INTRODUCED and sol.HOW_TO_ANSWER == fake.HOW_TO_ANSWER
    # every route says the same words; the founder's first name, else *The founder*
    one = fake.opening("Ada")
    assert one == fake.opening("Ada", True) == fake.opening("Ada", True, checked=True) == fake.opening("Ada", checked=True)
    assert "interview" not in one.lower() and fake.FULL_ROUTE not in one and one.startswith(fake.INTRODUCED)
    assert fake.opening(" ") == fake.OPENING and "The founder is exploring" in fake.OPENING
    assert fake.OPENING_BEFORE_287.startswith(fake.INTRODUCED_BEFORE_287)


def test_the_opening_said_on_each_link_kind():
    plain = {"kind": "FULL", "founderFirstName": "Ada", "gate": {"itemId": "g"}}
    assert fake.spoken_opening(plain) == fake.opening("Ada")
    solution = dict(plain, passages={"opening": "Ada believes payroll people -- the small ones -- have a problem."})
    assert fake.spoken_opening(solution) == (f"{fake.opening('Ada')} Ada believes payroll people, the small ones, have a "
                                             "problem.")
    # spec 175 FR-4 (keel-cloud 288 FR-11): the money link's opening is `passages.opening` whole (MoneyLink)
    assert fake.spoken_opening({"kind": "COMMERCIAL_LINK", "passages": {"opening": "x -- y"}}) == "x, y"
    assert fake.spoken_opening({"kind": "FULL", "passages": {"opening": "x"}}) == "x"             # no gate: money's
    assert fake.spoken_opening({"kind": "COMMERCIAL_LINK", "passages": {"opening": None}}) is None
    assert sol.served_record(dict(solution, story={}, plate={}))[0]["words"].startswith(fake.opening("Ada"))


def test_the_fake_readings_frames_are_keel_clouds():
    reading = _java("application/story/FakeStoryReadings.java")
    assert '"How do you handle it when "' in reading and '", how much does that cost you?"' in reading
    assert fake.fake_limit_question("The two systems never match.") == "How do you handle it when the two systems never match?"
    assert fake.fake_cost_question("A whole afternoon lost!") == "And a whole afternoon lost, how much does that cost you?"
    assert fake.LIMIT_FRAME.match(fake.fake_limit_question("X")) and fake.COST_FRAME.match(fake.fake_cost_question("Y"))
    # spec 180 FR-4: the plan lives at application/StoryFollowUps.java (keel-cloud 287, 298); its cap and 298's frame
    plan = _java("application/StoryFollowUps.java")
    assert re.search(r"MAX = 3;", plan), "the plan's cap"
    assert 'WAY_OPENS = "When you "' in plan and 'WAY_CLOSES = ", what gets in your way?"' in plan
    assert fake.WAY_FRAME.match("When you cube every pallet at the door, what gets in your way?")


def test_the_kinds_and_the_player_lines_are_cloud_287s():
    text = _need(JAVA / "domain/interviewer/ClipKind.java").read_text(encoding="utf-8")
    body = text.split("enum ClipKind", 1)[1]
    assert tuple(re.findall(r"^\s+([A-Z_]+)[,;]?$", body, re.M)) == fake.KINDS
    assert set(fake.PLAYER_LINES) <= set(fake.UNSPOKEN)
    spoken = fake.spoken([{"kind": k} for k in ("OPENING", "ITEM", "GOT_IT", "STORY_WAY", "PILOT")])
    assert [c["kind"] for c in spoken] == ["OPENING", "ITEM", "PILOT"]


# ------------------------------------------------------------------------------------------- FR-6 keel-web 283's words

def test_the_players_words_are_keel_web_283s():
    translate = _web("src/lib/translate.ts")
    for words in (ivs.RECORD_STOP_LABEL, ivs.RECORD_LINE, ivs.AI_HEAD_WHAT, ivs.TAP_TO_LISTEN, ivs.ENDED_NOTHING,
                  ivs.ORB_STAGE_LABEL, ivs.MIC_BLOCK):
        assert f'"{words}"' in translate, words
    assert "`${name} · AI research assistant`" in translate and ivs.face_mark("Ada") == "Ada · AI research assistant"
    assert "`${face}, the AI research assistant, on video`" in translate
    assert ivs.face_stage_label("Ada") == "Ada, the AI research assistant, on video"
    assert "`Listening · ${elapsed}`" in translate and ivs.record_listening() == "Listening · 0:00"
    for gone in (ivs.TAP_TO_HEAR_BEFORE_283, ivs.ENDED_NOTHING_BEFORE_283, ivs.MIC_BLOCK_BEFORE_283):
        assert f'"{gone}"' not in translate, gone                  # a comment may name the old words; no string does
    assert f'begin: "{ivs.FILM_BEGIN_WORDS}"' not in translate
    control = _web("src/components/interview/ai/RecordControl.tsx")
    for testid in (ivs.RECORD_ID, ivs.STOP_ID, ivs.RECORD_TIME_ID, ivs.RECORD_WAVE_ID):
        assert f'"{testid}"' in control, testid
    assert '"data-sound": ""' in control
    flow = _web("src/lib/aiInterviewFlow.ts")
    assert f"FILM_BEAT_MS = {ivs.FILM_BEAT_MS:_}".replace("_", "") in flow.replace("_", "")
    assert f"MAX_STORY_FOLLOW_UPS = {ivs.MAX_STORY_FOLLOW_UPS}" in flow and f'"{ivs.ASK_STORY_FOLLOW_UP}"' in flow
    assert ivs.MAX_STORY_FOLLOW_UPS == fake.MAX_STORY_FOLLOW_UPS
    assert f'"{ivs.FILM_CORNER}"' in _web("src/lib/story/StoryPlayer.tsx")
    assert 'data-testid="ai-film-begin"' not in _web("src/components/interview/ai/AiInterviewPlayer.tsx")


# ------------------------------------------------------------------------------------------- FR-3 the plan's faults

def _f(kind, item, text, **k):
    return {"kind": kind, "itemId": item, "text": text, "spoken": text, "clip": None, **k}


BOARD = {"limits": ["The two systems never match.", "Seasonal workers are entered by hand."],
         "cost": "A whole afternoon every run"}


def test_a_plan_by_298s_order_holds_and_each_break_is_named():
    """Spec 174 FR-3, re-cut by spec 180 FR-4 to keel-cloud 298's plan: the way first (alone on the story's answer),
    then the limitations or the way question, then the pains; the cap of three across both rounds. `good` is the two
    rounds as the page saw them: the way served alone, then its window's second round numbered on."""
    good = [_f("way", "s1", fake.STORY_WAY),
            _f("limit", "s2", fake.fake_limit_question(BOARD["limits"][1]), limitK=1),
            _f("cost", "s3", fake.fake_cost_question(BOARD["cost"]), costK=0)]
    asked = [{"question": f["text"]} for f in good]
    assert fake.story_follow_up_faults(good, asked, BOARD, story_item="g", fake_reading=True) == []
    assert fake.story_follow_up_faults([], [], BOARD, full=True) == []
    assert fake.story_follow_up_faults(good[:1], asked[:1], BOARD, story_item="g", fake_reading=True) == []
    # 298: the way question -- their way said back, a limit with no k -- on a live reading (never the fake's)
    wayq = _f("limit", "s2", "When you cube every pallet at the door, what gets in your way?")
    assert fake.story_follow_up_faults([wayq, good[2]], None, BOARD, story_item="g") == []
    assert any("names limitK" in f for f in fake.story_follow_up_faults([dict(wayq, limitK=0)], None, BOARD))
    assert any("no way question" in f for f in fake.story_follow_up_faults([wayq], None, BOARD, fake_reading=True))
    named = {
        "past the cap": good + [_f("cost", "s4", fake.STORY_COST)],
        "298's order": [good[1], good[0]],
        "own items": [good[0], dict(good[1], itemId="s1")],
        "not *How did you do it": [_f("way", "s2", "How was it?")],
        "outside 287's frame": [_f("limit", "s1", "Tell me more?", limitK=0)],
        "names limitK": [_f("limit", "s1", fake.STORY_LIMIT, limitK=0)],
        "not on the board": [_f("limit", "s1", fake.fake_limit_question("x"), limitK=5)],
        "the board's words": [_f("limit", "s1", fake.fake_limit_question("Something else."), limitK=0)],
        "told everything": good[:1],
        "said and written differ": [dict(good[1], spoken="How?")],
        "asked twice": [good[0], dict(good[0], itemId="s9")],
    }
    for why, served in named.items():
        faults = fake.story_follow_up_faults(served, None, BOARD, story_item="g", fake_reading=True,
                                             full=why == "told everything")
        assert any(why in f for f in faults), (why, faults)
    assert any("the page asked" in f for f in fake.story_follow_up_faults(good, asked[:1]))
    assert any("own items" in f for f in fake.story_follow_up_faults([dict(good[1], itemId="g")], story_item="g"))
    # a fixed line where the reading was refused holds (no k); the order of two limitations is the board's
    assert fake.story_follow_up_faults([_f("limit", "a", fake.STORY_LIMIT), _f("cost", "b", fake.STORY_COST)]) == []
    two = [_f("limit", "a", fake.fake_limit_question(BOARD["limits"][1]), limitK=1),
           _f("limit", "b", fake.fake_limit_question(BOARD["limits"][0]), limitK=0)]
    assert any("board's order" in f for f in fake.story_follow_up_faults(two, None, BOARD))


def test_the_strangers_answer_names_what_was_asked_or_says_the_script():
    q = fake.fake_limit_question("The two systems never match.")
    assert fake.story_follow_up_kind(q) == "limit" and fake.story_follow_up_kind(fake.STORY_WAY) == "way"
    assert fake.story_follow_up_kind(fake.fake_cost_question("Lost time")) == "cost"
    assert fake.story_follow_up_kind("How often does this happen to you?") is None
    said = fake.follow_up_answer(q)
    assert "the two systems never match" in said and not re.search(r"\d", said)
    assert "seasonal workers" in fake.follow_up_answer("How do you handle seasonal workers?")
    assert fake.follow_up_answer(fake.fake_cost_question("Errors getting through")).startswith("Errors getting through")
    for q_ in (fake.STORY_WAY, fake.STORY_LIMIT, fake.STORY_COST, "Something else?"):
        assert fake.follow_up_answer(q_).strip() and not re.search(r"\d", fake.follow_up_answer(q_))
    assert fake.follow_up_answer(q, ["We wait for the memo."], 0) == "We wait for the memo."
    assert fake.follow_up_answer(q, {"limit": ["We cope.", "Second."]}, 1) == "Second."
    assert fake.follow_up_answer(fake.STORY_WAY, {"limit": "x"}, 0) == fake.follow_up_answer(fake.STORY_WAY)
    # the fake reading on the return reads the generic answer as handled (no *nothing*, *can't*, *just cope*)
    assert not re.search(r"\b(nothing|no way|can't|cannot|just cope|don't have|not for us)\b", said.lower())


# ------------------------------------------------------------------------------------------- FR-2 the walk on a 283 page

@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        b = p.chromium.launch()
        yield b
        b.close()


#: keel-web 283's story window, restated: the record control in the sheet's foot (`data-sound` once a sound came in),
#: the stop that closes the window and posts the words to `transcribe`; the story's reply serves its follow-ups, each
#: asked on its own window (`data-ask="storyFollowUp"`) and stopped; then *Got it. Thank you.* and the next question.
#: `?none=1`: the story's reply serves none.
PLAYER_283 = """<div data-testid="ai-stage" data-phase="listening"></div>
<div data-testid="ai-sheet" data-step="gate" data-ask="story"><p class="iv-q">Think of the last time. Tell me how you
did it, what got in your way, and what it cost you.</p><div data-testid="ai-foot"></div></div><script>
window.__said = []; window.__windows = []; let open = true; let plan = []; let n = 0;
window.__listening = () => open; window.__recordStarts = [1];
const foot = () => document.querySelector('[data-testid=ai-foot]');
const sheet = () => document.querySelector('[data-testid=ai-sheet]');
function control() {
  foot().innerHTML = '<div data-testid="ai-record"><span data-testid="ai-record-wave"></span>'
    + '<p data-testid="ai-record-time">Listening · 0:00</p>'
    + '<button data-testid="ai-stop" aria-label="Tap when you are done speaking"></button>'
    + '<p class="aiv-rec__line">Tap when you are done speaking.</p></div>';
  document.querySelector('[data-testid=ai-stop]').onclick = stop;
}
control();
window.__say = (w) => { window.__said.push(w);
  setTimeout(() => { const r = document.querySelector('[data-testid=ai-record]'); if (r) r.setAttribute('data-sound', ''); }, 150);
  return true; };
async function stop() {
  open = false;
  const ask = sheet().getAttribute('data-ask');
  const words = window.__said.join(' '); window.__said = []; window.__windows.push([ask, words]);
  const itemId = ask === 'story' ? 'gate-1' : plan[n - 1].itemId;
  const r = await fetch('/v2/i/t1/interview/transcribe', { method: 'POST', headers: { 'content-type': 'application/json' },
    body: JSON.stringify({ itemId, maxSeconds: 120 }) });
  const j = await r.json();
  if (ask === 'story') { plan = j.storyFollowUps || []; n = 0; }
  else if (j.storyFollowUps) { plan = plan.concat(j.storyFollowUps); }   // keel-cloud 298: the way's window's second round
  if (n < plan.length) {
    const f = plan[n++];
    sheet().setAttribute('data-ask', 'storyFollowUp'); document.querySelector('.iv-q').textContent = f.text;
    document.querySelector('[data-testid=ai-stage]').setAttribute('data-phase', 'speaking');
    control();
    setTimeout(() => { document.querySelector('[data-testid=ai-stage]').setAttribute('data-phase', 'listening');
      open = true; window.__recordStarts.push(2); }, 200);
    return;
  }
  foot().innerHTML = '<span data-testid="ai-story-got-it" data-ack="gotIt">Got it. Thank you.</span>';
  setTimeout(() => { sheet().setAttribute('data-ask', 'main');
    document.querySelector('.iv-q').textContent = 'How often does this happen to you?'; foot().innerHTML = '';
    open = true; }, 300);
}
</script>"""

SERVED = [_f("limit", "su-1", fake.fake_limit_question(BOARD["limits"][1]), limitK=1),
          _f("cost", "su-2", fake.STORY_COST)]


def _player_page(browser, follow_ups, second_round: dict | None = None):
    """The stub stack: the story's window (`gate-1`) serves `follow_ups`; spec 180 FR-4 (keel-cloud 298 FR-3), a
    `story_follow_up` window on an item named in `second_round` serves that round (the way's window, numbered on)."""
    page = browser.new_page()
    page.route(f"{BASE}/**", lambda r: r.fulfill(status=200, content_type="text/html; charset=utf-8",
                                                 body=f"<!doctype html><html><body>{PLAYER_283}</body></html>"))

    def transcribe(route):
        body = route.request.post_data_json or {}
        item = body.get("itemId")
        reply = {"text": "words", **({"storyFollowUps": follow_ups} if item == "gate-1" else {}),
                 **({"storyFollowUps": second_round[item]} if second_round and item in second_round else {})}
        route.fulfill(status=200, content_type="application/json", body=json.dumps(reply))

    page.route("**/interview/transcribe", transcribe)
    page.goto(f"{BASE}/i/t1")
    return page


def test_the_story_is_stopped_and_each_follow_up_answered_on_its_own_window(browser, tmp_path):
    page = _player_page(browser, SERVED)
    try:
        p = ivs.Player(page, Recorder(tmp_path), patience=0.3)
        assert p.stop_drawn() and p.wait_story_window(timeout_s=2) == ivs.RECORD_LINE
        told = p.say_story("We waited six weeks. Nobody could say why.", pause_s=0.4,
                           answer_for=lambda q, n: fake.follow_up_answer(q, ["We key them in by hand."], n))
        windows = page.evaluate("() => window.__windows")
        transcripts = p.transcripts()
        served = p.served_follow_ups("gate-1")
    finally:
        page.close()
    assert told["by"] == "stop" and told["parts"] == ["We waited six weeks.", "Nobody could say why."]
    assert told["stopped"]["pressed"] and told["stopped"]["sound_after_ms"] is not None
    assert [a["question"] for a in told["follow_ups"]] == [f["text"] for f in SERVED]
    assert [a["said"] for a in told["follow_ups"]] == ["We key them in by hand.", "It cost me most of an afternoon."]
    assert all(a["stopped"]["pressed"] for a in told["follow_ups"]) and told["ack"] == ivs.LONG_GOT_IT
    assert windows == [["story", "We waited six weeks. Nobody could say why."],
                       ["storyFollowUp", "We key them in by hand."], ["storyFollowUp", "It cost me most of an afternoon."]]
    assert [t["itemId"] for t in transcripts] == ["gate-1", "su-1", "su-2"] and served == SERVED
    assert fake.story_follow_up_faults(served, told["follow_ups"], BOARD, story_item="gate-1", fake_reading=True) == []
    walked = {"rows": [{"story": "said", "told": told}], "served_follow_ups": served, "transcripts": transcripts,
              "plays": [[1, "", False, "op-1"]]}
    interview = {"gate": {"itemId": "gate-1", "storyPrompt": f"Think of the last time. {fake.STORY_ASK}"},
                 "interviewer": {"mark": fake.MARK, "clips": {"opening": {"clipId": "op-1"}}}}
    v = tvs.conversation_verdict(walked, interview, board=BOARD, fake_reading=True)
    assert v["ok"], v
    wrong = tvs.conversation_verdict(dict(walked, plays=walked["plays"] * 2),
                                     dict(interview, interviewer={"mark": fake.MARK_BEFORE_287,
                                                                  "clips": {"opening": {"clipId": "op-1"}}}))
    assert not wrong["ok"] and wrong["parts"]["the opening heard once"] is False
    assert wrong["parts"]["the served mark"] is False


def test_a_story_with_no_follow_up_is_acknowledged_at_once(browser, tmp_path):
    page = _player_page(browser, [])
    try:
        p = ivs.Player(page, Recorder(tmp_path), patience=0.3)
        told = p.say_story(il.DRY_RUN_STORY, parts=1)
        transcripts = p.transcripts()
    finally:
        page.close()
    assert told["by"] == "stop" and told["follow_ups"] == [] and told["ack"] == ivs.LONG_GOT_IT
    assert told["parts"] == [il.DRY_RUN_STORY]                                       # no done word on the stop
    # FR-4: the dry run serves none -- a served one or an asked one is the dry run's fault
    drawn = {"transcribed": [{"itemId": "g", "status": 200, "text": "hello"},
                             {"itemId": "g", "status": 200, "text": il.DRY_RUN_STORY, "maxSeconds": 120,
                              "storyFollowUps": transcripts[0]["storyFollowUps"]}],
             "story": {"reached": True, "told": told, "hold": {"ack": ivs.LONG_GOT_IT}}}
    assert il.dry_run_written_down(drawn, "g", il.DRY_RUN_STORY) == []
    drawn["transcribed"][1]["storyFollowUps"] = SERVED
    assert any("served the story's follow-ups" in f for f in il.dry_run_written_down(drawn, "g", il.DRY_RUN_STORY))


#: Spec 180 FR-4 (keel-cloud 298 FR-3): the way served alone on the story's answer; its own window's reply carries the
#: second round, numbered on (su-2, su-3) -- a limitation and the pain.
WAY_ALONE = [_f("way", "su-1", fake.STORY_WAY)]
SECOND_ROUND = {"su-1": [_f("limit", "su-2", fake.fake_limit_question(BOARD["limits"][0]), limitK=0),
                         _f("cost", "su-3", fake.STORY_COST)]}


def test_the_ways_window_serves_a_second_round_answered_on_its_own_windows(browser, tmp_path):
    """Spec 180 FR-4: the stub stack serves the way alone, then the second round on the way's `story_follow_up` window;
    the player answers all three on their own windows (the cap of three across both rounds), `served_follow_ups`
    reads both rounds in order, and the plan's faults are none."""
    page = _player_page(browser, WAY_ALONE, SECOND_ROUND)
    try:
        p = ivs.Player(page, Recorder(tmp_path), patience=0.3)
        assert p.stop_drawn() and p.wait_story_window(timeout_s=2) == ivs.RECORD_LINE
        told = p.say_story("It was late again.", parts=1,
                           answer_for=lambda q, n: fake.follow_up_answer(q, ["By hand, line by line."], n))
        windows = page.evaluate("() => window.__windows")
        transcripts = p.transcripts()
        served = p.served_follow_ups("gate-1")
    finally:
        page.close()
    both = WAY_ALONE + SECOND_ROUND["su-1"]
    assert [a["question"] for a in told["follow_ups"]] == [f["text"] for f in both]
    assert told["follow_ups"][0]["said"] == "By hand, line by line." and told["ack"] == ivs.LONG_GOT_IT
    assert [w[0] for w in windows] == ["story", "storyFollowUp", "storyFollowUp", "storyFollowUp"]
    assert [t["itemId"] for t in transcripts] == ["gate-1", "su-1", "su-2", "su-3"]
    assert transcripts[1]["storyFollowUps"] == SECOND_ROUND["su-1"] and transcripts[2]["storyFollowUps"] is None
    assert served == both
    assert fake.story_follow_up_faults(served, told["follow_ups"], BOARD, story_item="gate-1", fake_reading=True) == []
    walked = {"rows": [{"story": "said", "told": told}], "served_follow_ups": served, "transcripts": transcripts,
              "plays": [[1, "", False, "op-1"]]}
    interview = {"gate": {"itemId": "gate-1", "storyPrompt": f"Think of the last time. {fake.STORY_ASK}"},
                 "interviewer": {"mark": fake.MARK, "clips": {"opening": {"clipId": "op-1"}}}}
    assert tvs.conversation_verdict(walked, interview, board=BOARD, fake_reading=True)["ok"]
    # the window's faults: every story_follow_up window on an item one of the two rounds served
    wire = [{"itemId": "gate-1", "window": None, "maxSeconds": None, "status": 200, "text": "mic"}] + \
        [{"itemId": t["itemId"], "window": "story" if t["itemId"] == "gate-1" else "story_follow_up",
          "maxSeconds": 120, "status": 200, "text": "words"} for t in transcripts]
    assert fake.window_faults(wire, gate_item="gate-1", story_follow_up_items=[f["itemId"] for f in served],
                              story_told=True) == []


#: A number's window on keel-web 283: the record control, no quiet close -- the stop sends it.
NUMBER_283 = """<div data-testid="ai-stage" data-phase="listening"></div><div data-testid="ai-sheet" data-step="item">
<p class="iv-q">How many hours a week?</p><div data-testid="ai-record"><button data-testid="ai-stop"></button></div>
</div><script>window.__said = []; window.__stopped = 0; window.__listening = () => true; window.__recordStarts = [1];
window.__say = (w) => { window.__said.push(w); setTimeout(() =>
  document.querySelector('[data-testid=ai-record]').setAttribute('data-sound', ''), 100); return true; };
document.querySelector('[data-testid=ai-stop]').onclick = () => { window.__stopped += 1; };</script>"""


def test_a_number_said_on_the_record_control_is_stopped_and_an_option_window_is_not(browser, tmp_path):
    page = browser.new_page()
    page.route(f"{BASE}/**", lambda r: r.fulfill(status=200, content_type="text/html; charset=utf-8",
                                                 body=f"<!doctype html><html><body>{NUMBER_283}</body></html>"))
    page.goto(f"{BASE}/i/t1")
    try:
        p = ivs.Player(page, Recorder(tmp_path), patience=0.3)
        p.say("about three", look=False)
        stopped = page.evaluate("() => window.__stopped")
        p.say("about four", look=False, stop=False)
        held = page.evaluate("() => window.__stopped")
        page.evaluate("() => document.querySelector('[data-testid=ai-record]').remove()")
        p.say("yes", look=False)
        none = page.evaluate("() => window.__stopped")
    finally:
        page.close()
    assert stopped == 1 and held == 1 and none == 1 and p.stops[0]["pressed"] and p.stops[0]["said"] == "about three"


# ------------------------------------------------------------------------------------------- FR-3 the film's end

#: keel-web 283's film at its end: the player `ended`, the corner's two icons, no Begin -- and 1.5 s later it is gone.
FILM_283 = """<div data-testid="ai-stage" data-phase="story"></div><div data-testid="ai-story" data-kind="problem">
<div data-testid="story-player" data-state="ended"><div data-testid="ai-film-corner">
<button data-testid="ai-film-pause" disabled></button><button data-testid="ai-film-again"></button></div></div></div>
<script>setTimeout(() => { document.querySelector('[data-testid=ai-story]').remove();
  document.querySelector('[data-testid=ai-stage]').setAttribute('data-phase', 'listening'); }, 1500);</script>"""


def test_the_film_goes_on_by_itself_with_its_corner_and_no_begin(browser, tmp_path):
    page = browser.new_page()
    page.route(f"{BASE}/**", lambda r: r.fulfill(status=200, content_type="text/html; charset=utf-8",
                                                 body=f"<!doctype html><html><body>{FILM_283}</body></html>"))
    page.goto(f"{BASE}/i/t1")
    try:
        p = ivs.Player(page, Recorder(tmp_path), patience=1)
        end = tvs._film_end(p, page, 5_000)
        row = tvs._went_on_by_itself(p, page, {}, {"screen": "film"}, end)
    finally:
        page.close()
    assert end["by"] == "itself" and end["film"]["corner"] and not end["film"]["begin"]
    assert row["end_by"] == "itself" and row["at_end"]["corner"] and row["at_end"]["again"] and row["at_end"]["pause"]
    assert row["went_on_ms"] is not None and row["went_on_ms"] <= ivs.FILM_BEAT_MS + ivs.FILM_GO_ON_TOLERANCE_MS
    assert row["returned"]["story_gone"] and not row.get("stuck")


def test_a_film_before_283_still_ends_on_begin(browser, tmp_path):
    page = browser.new_page()
    body = FILM_283.replace('data-state="ended"', 'data-state="playing"').replace(
        "<script>", '<button data-testid="ai-film-begin">Begin the interview</button><script>')
    page.route(f"{BASE}/**", lambda r: r.fulfill(status=200, content_type="text/html; charset=utf-8",
                                                 body=f"<!doctype html><html><body>{body}</body></html>"))
    page.goto(f"{BASE}/i/t1")
    try:
        end = tvs._film_end(ivs.Player(page, Recorder(tmp_path)), page, 1_000)
    finally:
        page.close()
    assert end["by"] == "begin"


# ------------------------------------------------------------------------------------------- the marks and the record

def test_im22_reads_the_story_closed_by_the_stop():
    x = {"by": "stop", "status_before": ivs.RECORD_LINE, "save_before": {"shown": False},
         "save_after_final": {"shown": False}, "stopped": {"pressed": True, "sound_after_ms": 300},
         "follow_ups": [{"question": SERVED[0]["text"]}, {"question": SERVED[1]["text"]}],
         "served_follow_ups": SERVED, "presses": [{"testid": "ai-stop"}] * 3, "held_phase_seen": False,
         "held": {"status": marks.LONG_GOT_IT, "held": False, "went_on": True}, "said": "We waited.",
         "sent": "We waited.", "classified": 0, "question": "story", "next": "How often?"}
    ok, why = marks._the_storys_save({"story": x})
    assert ok, why
    assert marks.RECORD_LINE == ivs.RECORD_LINE and marks.INTERVIEWER_MARKS_VERSION == 21
    for broken in ({"presses": [{"testid": "ai-stop"}]}, {"follow_ups": SERVED[:0]}, {"status_before": ivs.STORY},
                   {"stopped": {"pressed": False}}, {"save_after_final": {"shown": True}}):
        assert not marks._the_storys_save({"story": {**x, **broken}})[0], broken


def test_the_film_walks_summary_keeps_the_follow_ups_and_names_a_broken_plan():
    told = {"by": "stop", "parts": ["We waited."], "ack": ivs.LONG_GOT_IT, "open_across": None, "held": False,
            "follow_ups": [{"n": 0, "question": SERVED[0]["text"], "said": "x"}]}
    walked = {"rows": [{"screen": "question", "story": "said", "said": "We waited.", "told": told}],
              "served_follow_ups": SERVED[:1]}
    summary = fs.walk_summary({"person": "p1"}, {"invitationId": "i1"}, walked)
    assert summary["story_follow_ups"] == {"served": SERVED[:1], "asked": [{"n": 0, "question": SERVED[0]["text"],
                                                                            "said": "x"}]}
    assert fs.told_faults([summary]) == []
    summary["story_follow_ups"]["served"] = SERVED
    assert any("follow-ups" in f["what"] for f in fs.told_faults([summary]))
    plan = fs.walk_plan({"person": "p", "screener": "yes", "gate": True, "follow_ups": ["a"]}, {}, own_label=None,
                        other_tasks=())
    assert plan["follow_ups"] == ["a"]
