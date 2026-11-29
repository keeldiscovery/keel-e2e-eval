"""Spec 175 -- the mirror of keel-cloud 288 (contract 99): registry 9 and Commitment retired, the counts and the corpus
read through it, the six beats, the links' new lines. Fake pages, fixtures and the siblings' sources; no model, no
stack, no network. A sibling missing is a skip by name."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from harness import interviewer_fake as fake
from harness import solution_surfaces as sol
from harness import story_screens as ss
from harness import vectors_script as vs
from instructions import corpus as corpus_mod
from instructions import registry as registry_mod
from stack.config import load_config

CLOUD = Path(load_config(validate=False).keel_cloud)
JAVA = CLOUD / "src" / "main" / "java" / "com" / "keeldiscovery" / "cloud"
REGISTRY_JSON = CLOUD / "src" / "main" / "resources" / "keel" / "dimension-registry.json"
FAKE_READINGS = CLOUD / ss.FAKE_READINGS


def _need(path: Path) -> Path:
    if not path.exists():
        pytest.skip(f"no {path}")
    return path


def _java(rel: str) -> str:
    return _need(JAVA / rel).read_text(encoding="utf-8")


def _const(text: str, name: str) -> str:
    found = re.search(rf'{name}\s*=\s*((?:"(?:[^"\\]|\\.)*"\s*\+?\s*)+);', text)
    assert found, name
    return "".join(re.findall(r'"((?:[^"\\]|\\.)*)"', found.group(1))).replace('\\"', '"')


# ------------------------------------------------------------------------------------------------ FR-1 the registry

def test_registry_nine_reads_eleven_keys_with_commitment_retired():
    registry = registry_mod.load(_need(REGISTRY_JSON))
    if not registry_mod.is_288(registry):
        pytest.skip("keel-cloud before 288 (registry 9)")
    assert registry.version >= registry_mod.REGISTRY_288 and len(registry.dimensions) == 11
    assert registry_mod.COMMITMENT_KEY not in registry.keys()
    per_vector = {v: sum(1 for d in registry.dimensions if d.vector == v) for v in registry_mod.VECTORS}
    assert per_vector == registry_mod.PER_VECTOR_288 == {"PROBLEM": 3, "SOLUTION": 3, "COMMERCIAL": 5}
    assert registry_mod.check_invariants(registry) == []
    assert [d.key for d in registry.slice("COMMERCIAL")] == [
        "commercial.existing_sacrifice", "commercial.price", "commercial.ability_to_pay",
        "commercial.buyer_payer_alignment", "commercial.purchase_friction"]
    # Buyer and payer's rows: at most 9 words (was 4)
    assert registry.by_key(registry_mod.BUYER_KEY).saves["max_words"] == 9 == vs.ROW_CAP[registry_mod.BUYER_KEY]
    assert vs.BUYER_ROW_CAP_BEFORE_288 == 4


def test_a_registry_before_nine_is_read_as_before():
    from tests import v9_fixtures as fx                                         # noqa: PLC0415
    before = fx.registry()
    assert not registry_mod.is_288(before) and registry_mod.COMMITMENT_KEY in before.keys()
    assert registry_mod.check_invariants(before) == []
    assert not corpus_mod.through_288_on(before) and not corpus_mod.through_288_on(None)


def test_the_gate_alone_carries_no_escape_where_commitment_is_gone():
    registry = registry_mod.load(_need(REGISTRY_JSON))
    if not registry_mod.is_288(registry):
        pytest.skip("keel-cloud before 288 (registry 9)")
    assert not [f for f in registry_mod.check_invariants(registry) if f.startswith("invariant 2")]
    assert registry.by_key(registry_mod.GATE_KEY).respondent.get("escape") is None


# ------------------------------------------------------------------------------------------------ FR-2 the counts

def test_the_corpus_reads_commitment_retired_and_06s_money_verdict_moved():
    expected = {"standings": {"commercial.commitment": {"status": "PEOPLE_DISAGREE"},
                              "commercial.price": {"status": "HOLDING_UP"}},
                "vector_verdicts": {"COMMERCIAL": {"verdict": "PEOPLE_DISAGREE", "deciding": "commercial.commitment"}}}

    class Nine:
        @staticmethod
        def keys():
            return ["commercial.price"]

    read = corpus_mod.expected_269("06-repeatline", expected, registry=Nine())
    assert "commercial.commitment" not in read["standings"] and "commercial.price" in read["standings"]
    assert read["vector_verdicts"]["COMMERCIAL"] == {"verdict": "TOO_FEW_TO_CALL",
                                                     "deciding": "commercial.existing_sacrifice"}
    before = corpus_mod.expected_269("06-repeatline", expected)                 # no registry: as recorded
    assert "commercial.commitment" in before["standings"]
    assert before["vector_verdicts"]["COMMERCIAL"]["verdict"] == "PEOPLE_DISAGREE"
    assert expected["standings"].get("commercial.commitment")                  # the record never rewritten


def test_the_moves_are_keel_clouds_own():
    fixture = CLOUD / "src/test/java/com/keeldiscovery/cloud/corpus/VectorCorpusFixture.java"
    text = _need(fixture).read_text(encoding="utf-8")
    if "SPEC_288_COMMERCIAL" not in text:
        pytest.skip("keel-cloud before 288's corpus read")
    for entry_id, (verdict, deciding) in corpus_mod.SPEC_288_COMMERCIAL.items():
        assert f'"{entry_id}", new String[] {{"{verdict}", "{deciding}"}}' in text
    decisions = (CLOUD / "src/test/java/com/keeldiscovery/cloud/corpus/DecisionChangeCorpusTest.java").read_text(
        encoding="utf-8")
    assert '"05-paidly", "NOT_YET"' in decisions
    from instructions import brief_facts as bf                                  # noqa: PLC0415
    assert bf.DECISION_CHANGE["05-paidly"]["sentence"].startswith("Not yet: Existing sacrifice did not hold")
    assert "also" not in bf.DECISION_CHANGE["06-repeatline"]


# ------------------------------------------------------------------------------------------------ FR-3 the six beats

def test_the_six_beats_are_keel_clouds():
    turns = _java("domain/story/StoryTurns.java")
    if "WHEN_ASK" not in turns:
        pytest.skip("keel-cloud before 288's six beats")
    assert f'WHEN_ASK = "{ss.WHEN_ASK}"' in turns and "LAST = 6;" in turns and "OTHER_TASKS = 6;" in turns
    for n, question in ss.STORY_QUESTIONS.items():
        assert f'"{question}"' in turns, (n, question)
    assert f'"{ss.WHEN_QUESTION_268}"' not in turns
    assert ss.BEATS == (1, 2, 3, 4, 5, 6) and ss.LAST_BEAT == ss.OTHER_TASKS_BEAT == 6


def test_the_script_answers_the_moments_ask_on_beat_two():
    script = json.loads(_need(FAKE_READINGS).read_text(encoding="utf-8"))
    if not ss.is_288_script(script):
        pytest.skip("keel-cloud's fake readings before 288")
    told = ss.said_turns(script)
    assert [n for n, _ in told] == [1, 2, 3, 4, 5, 6]
    assert ss.moment_asked(script) and ss.moment_answer(script)
    assert ss.moment_reading(script).get("circumstance") and ss.moment_beat(script) == 2
    assert ss.other_tasks_read(script) == [str(t) for t in ss.reading_of(script, 6)["other_tasks"]]


def test_a_script_on_268s_seven_is_read_as_before():
    seven = {"turns": [{"turn": n, "heard": f"beat {n}", "result": {"other_tasks": ["a", "b"]} if n == 7 else (
        {"circumstance": "c"} if n == 2 else {})} for n in (1, 2, 3, 4, 5, 7)]}
    assert [n for n, _ in ss.said_turns(seven)] == [1, 2, 3, 4, 5, 7]
    assert not ss.is_288_script(seven) and ss.other_tasks_beat(seven) == 7 and ss.moment_answer(seven) is None
    assert ss.other_tasks_read(seven) == ["a", "b"]


class _Call:
    """A fake founder's call: beat 2 asks the moment once, a /turns/7 is refused 422."""

    def __init__(self):
        self.sent: list[tuple[str, dict | None]] = []
        self.twos = 0

    def __call__(self, method, path, body):
        self.sent.append((path, body))
        n = int(path.rsplit("/", 1)[-1]) if "/story/turns/" in path else None
        if n == 7:
            return 422, {"code": "VALUE_OUT_OF_SHAPE"}
        if n == 2:
            self.twos += 1
            if self.twos == 1:
                return 200, {"ask": ss.WHEN_ASK, "next": 2, "story": {"person": {"job": "check"}}}
            return 200, {"next": 3, "story": {"person": {"job": "check", "when": "pay run"}}}
        if n == 6 and body and not body.get("done"):
            return 200, {"next": 6, "story": {"otherTasks": ["a"]}}
        return 200, {"next": "check" if n == 6 else n + 1, "story": {}}


def test_the_wire_teller_answers_beat_twos_ask_on_turns_two():
    call = _Call()
    wire = ss.StoryWire(call, "p1")
    seen = wire.tell([(n, f"beat {n}") for n in ss.BEATS], moment="Every pay period")
    paths = [p.rsplit("/", 1)[-1] for p, _ in call.sent]
    assert paths == ["1", "2", "2", "3", "4", "5", "6", "6"]           # beat 6 closed by `done: true`
    assert call.sent[2][1] == {"text": "Every pay period"}
    two = next(s for s in seen if s["turn"] == 2)
    assert two["ask"] == ss.WHEN_ASK and two["next"] == "3"
    assert "7" not in paths


# ------------------------------------------------------------------------------------------------ FR-4 the links

def test_the_solution_links_words_are_keel_cloud_288s():
    link = _java("application/SolutionLink.java")
    if "has been talking to" not in link:
        pytest.skip("keel-cloud before 288's link words")
    for name, ours in (("TO_THE_FILM", sol.TO_THE_FILM), ("BELIEVES", sol.OPENING), ("BELIEVES_SPLIT", sol.OPENING_SPLIT),
                       ("PLATE_BEFORE", sol.PLATE_BEFORE), ("PLATE_AFTER", sol.PLATE_AFTER)):
        assert _const(link, name) == ours, name
    assert fake.TO_THE_FILM == sol.TO_THE_FILM
    card = _java("application/CallScriptComposer.java")
    for name, ours in (("BELIEVE_FIRST", sol.OPENING_FIRST), ("PLATE_BEFORE_FIRST", sol.PLATE_BEFORE_FIRST),
                       ("PLATE_AFTER_FIRST", sol.PLATE_AFTER_FIRST)):
        assert _const(card, name) == ours, name


def _solution(**over) -> dict:
    iv = {"founderFirstName": "Ada",
          "passages": {"opening": "Ada has been talking to payroll practitioners about checking the payroll.",
                       "toTheFilm": sol.TO_THE_FILM},
          "gate": {"question": "In the last month, have you encountered this issue?",
                   "condition": {"question": "Do you run payroll?"}},
          "story": {"scenes": [{}], "readInstead": ["One."]},
          "ideaStory": {"scenes": [{}], "readInstead": ["Two."], "plate": {"name": "Runcheck"}},
          "plate": {"name": "Runcheck", "tagline": "T", "before": "Ada has built Runcheck for this.",
                    "after": sol.PLATE_AFTER},
          "pilot": {"question": "Would you try Runcheck for real?"}}
    iv.update(over)
    return iv


def test_the_solution_link_holds_288s_words_and_272s_where_still_served():
    assert sol.link_faults(_solution(), founder="Ada", name="Runcheck", tagline="T") == []
    # 288: *First, one question.* is no longer said, even with a screener
    said = _solution(passages={"opening": "Ada has been talking to payroll practitioners. First, one question.",
                               "toTheFilm": sol.TO_THE_FILM})
    assert sol.link_faults(said, founder="Ada", name="Runcheck", tagline="T")
    # a link still serving 272's words is read by 272's
    old = _solution(passages={"opening": "Ada believes payroll practitioners have a problem when they check it. First, "
                                         "one question.", "toTheFilm": sol.TO_THE_FILM_BEFORE_288},
                    plate={"name": "Runcheck", "tagline": "T", "before": "Now Ada has built Runcheck.",
                           "after": sol.PLATE_AFTER_BEFORE_288})
    assert not sol.is_288_link(old) and sol.link_faults(old, founder="Ada", name="Runcheck", tagline="T") == []
    mixed = _solution(plate={"name": "Runcheck", "tagline": "T", "before": "Now Ada has built Runcheck.",
                             "after": sol.PLATE_AFTER})
    assert sol.link_faults(mixed, founder="Ada", name="Runcheck", tagline="T")


def test_the_cards_first_person_is_288s():
    script = {"passages": [
        {"kind": "intro", "text": {"third": "x", "first": "I'm exploring ... I have been talking to payroll people."}},
        {"kind": "plate", "before": {"third": "Ada has built Runcheck for this.", "first": "I have built Runcheck for this."},
         "after": {"third": sol.PLATE_AFTER, "first": sol.PLATE_AFTER_FIRST}}]}
    assert sol.first_person_faults(script, name="Runcheck") == []
    believed = json.loads(json.dumps(script))
    believed["passages"][0]["text"]["first"] = "I believe payroll people have a problem."
    assert sol.first_person_faults(believed, name="Runcheck")
    old = {"passages": [{"kind": "intro", "text": {"first": "I believe payroll people have a problem."}},
                        {"kind": "plate", "before": {"first": "Now I have built Runcheck."},
                         "after": {"third": sol.PLATE_AFTER_BEFORE_288, "first": sol.PLATE_AFTER_FIRST_BEFORE_288}}]}
    assert sol.first_person_faults(old, name="Runcheck") == []


def test_the_money_links_words_are_keel_cloud_288s():
    money = _java("application/MoneyLink.java")
    for name, ours in (("SAME_PERSON", fake.MONEY_SAME_PERSON), ("DECISION_MAKER", fake.MONEY_DECISION_MAKER),
                       ("CHECK_FIRST", fake.MONEY_CHECK_FIRST), ("AFTER_THE_FILM", fake.MONEY_AFTER_THE_FILM),
                       ("AFTER_THE_FILM_ONE", fake.MONEY_AFTER_THE_FILM_ONE)):
        assert _const(money, name) == ours, name
    assert fake.money_after_the_film(1) == fake.MONEY_AFTER_THE_FILM_ONE
    assert fake.money_after_the_film(4) == "Then I'll ask you four questions on whether it would be worth paying for."


def _money(*, decider: bool = True, check_first: bool = True, items: int = 4) -> dict:
    founder, name = "Ada", "Runcheck"
    if decider:
        opening = (f"Hi! I'm Keel's AI research assistant. {founder} is exploring something your team may deal with: "
                   f"checking the payroll. {founder} has been talking to payroll practitioners and has built {name} for "
                   "it. I'll show it to you briefly and ask you a few questions about whether it would be worth paying "
                   "for. There are no right or wrong answers. You can say the answer that fits or simply tap it."
                   + (f" {fake.MONEY_CHECK_FIRST}" if check_first else ""))
    else:
        opening = (f"{fake.opening(founder)} {founder} has been talking to payroll practitioners about checking the "
                   f"payroll, and has built {name} for it. Let's see it, then a few questions on the money side.")
    iv = {"kind": "COMMERCIAL_LINK" if decider else "FULL", "founderFirstName": founder,
          "passages": {"opening": opening, "toTheFilm": None, "afterTheFilm": fake.money_after_the_film(items)},
          "plate": {"name": name, "before": f"Payroll goes out wrong. {founder} has built {name} for this.",
                    "after": fake.MONEY_PLATE_AFTER},
          "ideaStory": {"scenes": [{}], "plate": {"name": name}},
          "parts": [{"part": 3, "items": [{"itemId": f"i{k}"} for k in range(items)]}]}
    if check_first:
        iv["condition"] = {"question": "Do you sign off payroll tools?"}
    return iv


def test_the_money_link_where_the_idea_film_is_built():
    assert fake.is_money_film_link(_money())
    assert sol.money_link_faults(_money(), founder="Ada", name="Runcheck") == []
    assert sol.money_link_faults(_money(check_first=False), founder="Ada", name="Runcheck") == []
    assert sol.money_link_faults(_money(decider=False, check_first=False), founder="Ada", name="Runcheck") == []
    one = _money(items=1)
    assert one["passages"]["afterTheFilm"] == fake.MONEY_AFTER_THE_FILM_ONE
    assert sol.money_link_faults(one, founder="Ada", name="Runcheck") == []
    # the old idea paragraph's count, a belief said, the bridge served: faults
    counted = _money()
    counted["passages"]["afterTheFilm"] = "Last, the money side. Four questions."
    assert sol.money_link_faults(counted, founder="Ada", name="Runcheck")
    believed = _money()
    believed["plate"]["after"] = "and believes it solves this. Let us see."
    assert any("plate" in f or "plate.after" in f for f in sol.money_link_faults(believed, founder="Ada",
                                                                                 name="Runcheck"))
    bridged = _money()
    bridged["passages"]["toTheFilm"] = sol.TO_THE_FILM
    assert {"toTheFilm": sol.TO_THE_FILM, "want": None} in sol.money_link_faults(bridged, founder="Ada", name="Runcheck")
    # a typed idea with no film: not this check's
    assert sol.money_link_faults(dict(_money(), plate=None), founder="Ada", name="Runcheck") == []
    # the opening clip is passages.opening whole
    assert fake.spoken_opening(_money()) == _money()["passages"]["opening"]


def test_the_money_links_spoken_order_says_the_plate_not_the_paragraph():
    from evals import interviewer_marks as im                                   # noqa: PLC0415
    role = {"kind": "COMMERCIAL_LINK", "money_film": True, "parts": [{"part": 3, "items": ["commercial.price"]}]}
    assert im._expected_kinds(role) == [("OPENING", None), ("PLATE_BEFORE", None), ("PLATE_AFTER", None),
                                        ("COMMERCIAL", None), ("ITEM", "commercial.price"), ("PILOT", None),
                                        ("THANKS", None)]
    role["money_film"] = False
    assert ("SOLUTION", None) in im._expected_kinds(role)


# ------------------------------------------------------------------------------------------------ FR-5 the wire

def test_who_decides_sends_the_title_alone_and_the_cloud_derives_the_role():
    assert vs.role_from_title("CFO") == "the CFO" and vs.role_from_title("Head of Finance") == "the head of finance"
    assert vs.role_from_title("The board") == "the board" and vs.role_from_title(" ") is None
    persona = _need(JAVA / "domain/vectors/PersonaModel.java").read_text(encoding="utf-8")
    assert 'matches("(?i)^(the|a|an|our|their)\\\\s.*") ? plain : "the " + plain' in persona
    decider = {"kind": "SOMEONE_ELSE", "role": "agency", "title": "Agency owner"}
    assert vs.decider_sent(decider, title_alone=True) == {"kind": "SOMEONE_ELSE", "title": "Agency owner"}
    assert vs.decider_role_served(decider, title_alone=True) == "the agency owner"
    assert vs.decider_sent(decider, title_alone=False) == decider                  # a page with the role box
    assert vs.decider_role_served(decider, title_alone=False) == "agency"
    assert vs.decider_sent({"kind": "SAME_PERSON"}, title_alone=True) == {"kind": "SAME_PERSON"}
    project = _java("domain/project/Project.java")
    assert "needs that person's job title" in project and "name their job title, e.g. 'CFO'" in project


def test_the_buyer_payer_and_purchase_steps_wire_is_contract_99s():
    import yaml                                                                 # noqa: PLC0415
    api = yaml.safe_load(_need(CLOUD / "canon" / "openapi-v2.yaml").read_text(encoding="utf-8"))
    paths = api["paths"]
    assert any(p.endswith(vs.BUYER_PAYER_PATH) and "put" in v for p, v in paths.items())
    assert any(p.endswith(vs.PURCHASE_STEPS_PATH) and "get" in v for p, v in paths.items())
    assert vs.buyer_payer_body(3, " The  CFO signs ") == {"expectedRevision": 3, "text": "The CFO signs"}
    assert vs.buyer_payer_reply_faults({"revision": 4, "rows": [], "decidesAlone": True, "roles": []}) == []
    assert vs.buyer_payer_reply_faults({"revision": 4, "rows": [], "decidesAlone": "no", "roles": ["a", "b", "c"]})
    good = {"proposedSteps": ["A security review", "A legal check", "A budget sign-off", "A pilot on one site"]}
    assert vs.purchase_steps_faults(good) == []
    assert vs.purchase_steps_faults({"proposedSteps": good["proposedSteps"][:3]})
    assert vs.purchase_steps_faults({"proposedSteps": good["proposedSteps"] + ["a step of far more than six words"]})
    assert vs.purchase_steps_faults(None)


def test_the_commitment_step_is_not_walked_on_registry_nine():
    from tests import v9_fixtures as fx                                         # noqa: PLC0415
    entry = fx.entry(fx.ENTRY_B2B)
    assert not vs.commitment_retired(entry) and registry_mod.COMMITMENT_KEY in vs.calibrated_keys(entry, "COMMERCIAL")

    class Nine:
        @staticmethod
        def keys():
            return [k for k in fx.registry().keys() if k != registry_mod.COMMITMENT_KEY]

    import dataclasses                                                          # noqa: PLC0415
    nine = dataclasses.replace(entry, registry=Nine())
    keys = vs.calibrated_keys(nine, "COMMERCIAL")
    assert vs.commitment_retired(nine) and registry_mod.COMMITMENT_KEY not in keys
    assert len(keys) <= vs.CALIBRATION_MAX_ANSWERS
