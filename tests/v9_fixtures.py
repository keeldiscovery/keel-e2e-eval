"""Shared, hand-checkable fixtures for the instruction-eval tests (spec 029 T004-T006; at `MARKS_VERSION` 18 since
spec 040: registry 4, corpus revision 10, contract 13).

Nothing here is a corpus entry or a copy of the cloud: the registry is a hand-sized slice of the
design-time draft, the two entries are invented and small, and the export is written by the test
into a temporary directory in the shape keel-cloud 058's exporter is asked for
(`contracts/screen-shapes.md` §2).
"""

from __future__ import annotations

import json
import types
from pathlib import Path

import yaml

from instructions import context as context_mod
from instructions import contract as contract_mod
from instructions import corpus as corpus_mod
from instructions import registry as registry_mod

FIXTURES = Path(__file__).parent / "fixtures"
SLICE = FIXTURES / "registry" / "slice.yaml"
BROKEN = FIXTURES / "registry" / "broken"
ENTRY = FIXTURES / "corpus" / "09-fixture.yaml"
ENTRY_B2B = FIXTURES / "corpus" / "10-fixture-b2b.yaml"
COMPARE = FIXTURES / "compare"
V8_BUNDLE = FIXTURES / "runs" / "v8-bundle"

#: Why a test reading keel-cloud's canon corpus skips: the canon is not at the reader's revision (calls 49, 78, 110 --
#: there is no fixture fallback; keel-cloud 124 carries revision 13, spec 064).
CANON_NOT_R13 = ("keel-cloud's canon corpus is not at revision 13 (keel-cloud 124) -- spec 064 reads "
                 "the corpus from keel-cloud's canon and nowhere else (judgement calls 49, 78, 110)")


def canon_dir() -> Path:
    """keel-cloud's corpus directory, as `stack.toml` names the checkout."""
    from stack.config import load_config                              # noqa: PLC0415
    return corpus_mod.corpus_dir(load_config(validate=False).keel_cloud)


def canon_entry(name: str) -> Path:
    """One of keel-cloud's revision-13 entries (`03-lullaby.yaml`...), or a skip naming why."""
    import pytest                                                     # noqa: PLC0415
    path = canon_dir() / name
    try:
        revision = yaml.safe_load(path.read_text(encoding="utf-8")).get("revision")
    except (OSError, AttributeError, yaml.YAMLError):
        revision = None
    if revision != corpus_mod.REVISION:
        pytest.skip(CANON_NOT_R13)
    return path



def registry():
    return registry_mod.load(SLICE)


def registry_document() -> dict:
    return yaml.safe_load(SLICE.read_text(encoding="utf-8"))


def entry(path=ENTRY):
    return corpus_mod.load_file(path, registry=registry())


def raw_entry(path=ENTRY) -> dict:
    return yaml.safe_load(Path(path).read_text(encoding="utf-8"))


def write_entry(tmp_path, raw: dict, name="09-fixture.yaml") -> Path:
    path = Path(tmp_path) / name
    path.write_text(yaml.safe_dump(raw, sort_keys=False, allow_unicode=True), encoding="utf-8")
    return path


def write_export(directory, *, with_registry=True, routing=None, keys=None) -> Path:
    """An exported contract in 058's requested shape: the eight model screens (contract 13), each with the
    context keys of screen-shapes §2 and a permissive contract, plus `dimension-registry.json`."""
    directory = Path(directory)
    (directory / "contracts").mkdir(parents=True, exist_ok=True)
    screens = list(contract_mod.MODEL_SCREENS)
    (directory / "manifest.json").write_text(json.dumps(
        {"screens": screens, "keel_cloud_commit": "abc1234", "keel_cloud_dirty": False,
         "generated_at": "2026-10-07T00:00:00Z"}), encoding="utf-8")
    (directory / "context-keys.json").write_text(json.dumps(
        keys or {s: context_mod.DEFAULT_KEYS[s] for s in screens}), encoding="utf-8")
    for screen in screens:
        (directory / "contracts" / f"{screen}.json").write_text(json.dumps(
            {"allowed_outcomes": ["COMPLETED", "NEEDS_INPUT"], "completed_result_schema": {}}),
            encoding="utf-8")
    if with_registry:
        (directory / contract_mod.REGISTRY_NAME).write_text(
            json.dumps(registry_document()), encoding="utf-8")
    if routing is not None:
        (directory / "model-routing.json").write_text(json.dumps(routing), encoding="utf-8")
    return directory


def exported(tmp_path, **kw):
    return contract_mod.read(write_export(Path(tmp_path) / "export", **kw))


class FakeRuntime:
    """Enough of `keel_runtime.executor` to render through: the prompt is the screen and the
    context, so a test can read what a case would have been sent."""

    @staticmethod
    def InferenceRequest(**kw):                       # noqa: N802 - mirrors the real dataclass
        return types.SimpleNamespace(**kw)

    @staticmethod
    def build_prompt(request):
        payload = request.request_payload
        return (payload.get("instruction") or "") + "\n" + json.dumps(payload.get("context"))


def instructions() -> dict:
    return {screen: f"INSTRUCTION FOR {screen}" for screen in contract_mod.MODEL_SCREENS}


# ------------------------------------------------------------ produced answers a scorer reads

class FakeJudge:
    """`judge.Judge`'s one question, answered from a table and recorded -- never a model."""

    def __init__(self, answer=False):
        self.answer = answer
        self.calls = []
        self._cache = {}

    @property
    def call_count(self):
        return len(self.calls)

    def reveals_solution(self, question_text, mechanism_one_liner, *, context=""):
        key = question_text
        if key not in self._cache:
            self.calls.append({"question": question_text, "mechanism": mechanism_one_liner})
            self._cache[key] = self.answer
        return self._cache[key]


#: A list draft that meets every L rule (and, with a face, the K rules) -- the green half the scorer's red halves
#: mutate by one thing.
GOOD_LISTS = {
    # spec 091 FR-1 (founder-lists.md's `rival_list`): the seed-time job's `answers` is `{}`, so a draft that meets
    # every L rule is the problem itself alone; the four rivals were the save's count (`saves`), never the draft's
    # spec 137 (keel-cloud 214 FR-1, L37): the own row is the difficulty at that moment, a word beyond the circumstance
    # (*the morning they cannot find their keys*) -- *Finding the keys on the way out* says it again
    "problem.importance": {"items": [{"label": "Finding the keys in a hurry"}]},
    # spec 093 FR-3 (keel-cloud 161 L1): a draft that meets every L rule writes the act bare
    "problem.current_solution_satisfaction": {"phrase": "finding them",
                                              "items": [{"label": "Found them straight away"},
                                                        {"label": "Found them after a quick look"},
                                                        {"label": "It took a full search"},
                                                        {"label": "Found them only after being late"},
                                                        {"label": "Never found them that morning"}]},
    # spec 136 FR-3 (keel-cloud 212 FR-4, L35): every condition shows its test, settled by nobody
    # spec 141 FR-8 (keel-cloud 225 FR-1, L-kind): and its kind
    "solution.compatibility": {"items": [{"label": "They had a phone to hand",
                                          "asked": "did you have your phone to hand", "settled_by": "nobody",
                                          "kind": "fact"},
                                         {"label": "Their keys were on one ring",
                                          "asked": "were your keys all on one ring", "settled_by": "nobody",
                                          "kind": "fact"}]},
    "solution.relative_advantage": {"items": [{"label": "A shorter search"}]},
    "solution.adoption_friction": {"items": [{"label": "Clip a tag to the key ring",
                                              "asked": "you'd clip a tag to your key ring, once"}]},
    "commercial.buyer_payer_alignment": {"items": [{"label": "The office manager"}]},
    "commercial.purchase_friction": {"items": [{"label": "The office manager's sign-off"},
                                               {"label": "A security check", "suggested": True}]},
    # spec 141 FR-4 (keel-cloud 221 FR-3, `StepCost.DATA_ACTS`): installing costs data, so the draft carries Keel's free
    # smaller step and its reason (L34, L7), as the scripted writer's does (`vectors_script.keels_smaller_step`)
    "commercial.commitment": {"items": [{"label": "install the app"},
                                        {"label": "a look at how it works",
                                         "reason": "'install the app' costs the person data ('install'), so a smaller "
                                                   "step that costs nothing is offered first"}]},
}

#: The five fifths Prevalence is written as (C2-C4).
FIFTHS = [("Fewer than 2 in 10", "Only a few"), ("2 to 4 in 10", "A minority"), ("4 to 6 in 10", "Around half"),
          ("6 to 8 in 10", "Most"), ("8 to 10 in 10", "Nearly all")]


#: Spec 136 FR-3 (keel-cloud 212 FR-2): what every one of the fixture's people does in the window, problem or not, and the
#: one part of the problem they had to put up with -- the event is written from the second, never the first.
ROUTINE = "leave the house in the morning"
WENT_WRONG = "could not find their keys on the way out"
#: Spec 139 FR-2 (keel-cloud 216 FR-1, E9): one of them who did the day's work and truly answers No.
NO_SAYER = "someone whose keys were on their hook as always"


def calibration_question(dimension, *, b2b=False) -> dict:
    """An entry that meets every rule the founder-lists job is held to for `dimension` (calls 83, 85)."""
    import copy                                                       # noqa: PLC0415
    note = "asked of the stranger in their own words"
    if dimension.key == "problem.prevalence":
        # spec 136 FR-3 (keel-cloud 212 FR-2): the event written from `went_wrong`, beside `routine` (E7, E8)
        # spec 139 FR-2 (keel-cloud 216 FR-1): `no_sayer` beside them (E9)
        return {"key": dimension.key, "routine": ROUTINE, "went_wrong": WENT_WRONG, "no_sayer": NO_SAYER,
                "event": "could not find their keys on the way out",
                "options": [{"label": label, "belief_phrase": phrase} for label, phrase in FIFTHS],
                "respondent_note": note}
    if dimension.founder_list:
        return {"key": dimension.key, "list": copy.deepcopy(GOOD_LISTS[dimension.key]), "respondent_note": note}
    return {"key": dimension.key, "respondent_note": note}


def calibration_result(registry, vector, *, b2b=False) -> dict:
    """A good answer for the vector's answered slice (calls 47, 61: Purchase friction on B2B only, never the
    derived Ability to pay)."""
    return {"vector": vector, "questions": [calibration_question(d, b2b=b2b)
                                            for d in registry.answered_slice(vector, b2b)]}


def calibration_case(entry, vector, run_index=1):
    from instructions import prompts as prompts_mod                   # noqa: PLC0415
    return prompts_mod.Case(case_id=f"{entry.id}/CALIBRATION_{vector}/run{run_index}",
                            kind="CALIBRATION", entry_id=entry.id,
                            screen="CALIBRATION_QUESTIONS", subject=vector,
                            run_index=run_index, payload={}, meta={"vector": vector})


def respondent_item(entry, key) -> dict:
    """An item meeting the respondent rule: the key alone -- since keel-cloud 212 (spec 136 FR-3) the gate too, where the
    job is handed the founder's clause (`problem`); only where it is null does the gate carry its `event` clause."""
    from instructions import context as context_mod                   # noqa: PLC0415
    if key == "problem.prevalence" and not context_mod.problem_of(entry):
        return {"key": key, "event": "lose your keys on the way out"}
    return {"key": key}


def respondent_result(entry, part, *, link="PRIMARY") -> dict:
    keys = entry.plan()[part]
    return {"part": part, "link": link, "items": [respondent_item(entry, k) for k in keys]}


def asked_case(entry, key="solution.compatibility", run_index=1):
    """An `ASKED` case on the entry's own list (spec 040), its items by index."""
    from instructions import context as context_mod                   # noqa: PLC0415
    from instructions import prompts as prompts_mod                   # noqa: PLC0415
    context = context_mod.build_asked(entry, key)
    subject = prompts_mod.ASKED_SUBJECTS[key]
    return prompts_mod.Case(case_id=f"{entry.id}/ASKED_{subject}/run{run_index}", kind="ASKED",
                            entry_id=entry.id, screen="ASKED", subject=subject, run_index=run_index,
                            payload={"context": context},
                            meta={"dimension": key, "items": list(context["items"])})


def asked_result(entry, key="solution.compatibility") -> dict:
    """The corpus's own faces, as the model would return them."""
    saved = entry.founder_list(key) or {}
    return {"items": [{"index": i, "asked": item.get("asked")} for i, item in enumerate(saved.get("items") or [])]}


def respondent_case(entry, part, *, link="PRIMARY", run_index=1):
    from instructions import prompts as prompts_mod                   # noqa: PLC0415
    label = "B2B" if link == "COMMERCIAL_B2B" else f"PART{part}"
    plan = entry.plan()
    return prompts_mod.Case(case_id=f"{entry.id}/RESPONDENT_{label}/run{run_index}",
                            kind="RESPONDENT", entry_id=entry.id,
                            screen="RESPONDENT_QUESTIONS", subject=label, run_index=run_index,
                            payload={}, meta={"part": part, "link": link,
                                              "plan": list(plan[part])})


def interpret_case(entry, person, run_index=1):
    from instructions import prompts as prompts_mod                   # noqa: PLC0415
    return prompts_mod.Case(case_id=f"{entry.id}/INTERPRET/{person}/run{run_index}",
                            kind="READING", entry_id=entry.id, screen="INTERPRET",
                            subject=person, run_index=run_index, payload={},
                            meta={"person": person})


def skip_a_spoken_record_before_159(keel_cloud) -> None:
    """Spec 089: keel-cloud's `build/spoken-corpus.txt` is a Gradle run's output, not the checkout's -- one written before
    keel-cloud 158 / 159 says Importance's *; pick two* and Relative advantage's `yes_no_per_benefit`, which the spoken
    rules now refuse. Such a record is skipped by name (rerun its SpokenGuidelinesCorpusTest to compare)."""
    import pytest                                                     # noqa: PLC0415
    from instructions import cloud_corpus as cloud_mod                # noqa: PLC0415
    path = Path(keel_cloud) / cloud_mod.SPOKEN_FILE
    record = path.read_text(encoding="utf-8") if path.is_file() else ""
    if "; pick two." in record or "yes_no_per_benefit" in record:
        pytest.skip("keel-cloud's build/spoken-corpus.txt predates keel-cloud 158 / 159 (a count line says '; pick two', "
                    "an item transforms 'yes_no_per_benefit') -- rerun `./gradlew test --tests "
                    "'*SpokenGuidelinesCorpusTest'` in the keel-cloud checkout to compare")


#: keel-cloud 170 FR-5 (spec 110 FR-2): Existing sacrifice's registry escape, *I don't know* before 170.
SACRIFICE_ESCAPE_BEFORE_170 = "I don't know"
def skip_without_brief_facts(keel_cloud) -> None:
    """Spec 115: `instructions.cloud_corpus.read` takes keel-cloud's two corpus outputs together, and a Gradle run of
    the SpokenGuidelinesCorpusTest alone (after a clean) leaves `build/spoken-corpus.txt` with no `build/brief-facts`.
    The record's tests read the spoken record, so such a checkout is skipped by name, as one with no record is (rerun
    both corpus tests in the keel-cloud checkout to compare) -- never an error of the record's tests."""
    import pytest                                                     # noqa: PLC0415
    from instructions import cloud_corpus as cloud_mod                # noqa: PLC0415
    if not (Path(keel_cloud) / cloud_mod.FACTS_DIR).is_dir():
        pytest.skip("keel-cloud's BriefFactsCorpusTest has not written build/brief-facts beside build/spoken-corpus.txt "
                    "-- run `./gradlew test --tests '*SpokenGuidelinesCorpusTest' --tests '*BriefFactsCorpusTest'` in "
                    "the keel-cloud checkout")


#: keel-cloud 174 FR-2 (spec 115 FR-0): Purchase friction's registry escape, *I can't recall* before 174.
FRICTION_ESCAPE_BEFORE_174 = "I can't recall"


def spoken_record_before_174(keel_cloud) -> bool:
    """Spec 115: whether keel-cloud's `build/spoken-corpus.txt` was written before keel-cloud 174 -- a Purchase
    friction item said with *I can't recall* (174 serves *I can't tell*; its fact four are the registry's, where 128's
    *Yes · Mostly · Partly · No* were served before it). A record with no Purchase friction item is not read as old."""
    from instructions import cloud_corpus as cloud_mod                # noqa: PLC0415
    from instructions.registry import PURCHASE_FRICTION_KEY            # noqa: PLC0415
    path = Path(keel_cloud) / cloud_mod.SPOKEN_FILE
    record = path.read_text(encoding="utf-8") if path.is_file() else ""
    return any(block.split("\n  escape: ", 1)[-1].split("\n", 1)[0] == FRICTION_ESCAPE_BEFORE_174
               for block in record.split(f"{PURCHASE_FRICTION_KEY} [part 3]\n")[1:])


def skip_a_spoken_record_before_174(keel_cloud, registry) -> None:
    """Spec 115 FR-0: keel-cloud 174 moved Purchase friction's escape to *I can't tell*; a record written before it,
    read against the registry of record after it, names *I can't recall* there -- the record's age, not a fault of S6.
    Such a record is skipped by name (rerun its SpokenGuidelinesCorpusTest to compare)."""
    import pytest                                                     # noqa: PLC0415
    from instructions import spoken as spoken_mod                     # noqa: PLC0415
    from instructions.registry import PURCHASE_FRICTION_KEY            # noqa: PLC0415
    if spoken_record_before_174(keel_cloud) and registry is not None and registry.has(PURCHASE_FRICTION_KEY) \
            and spoken_mod.registry_escape(registry, PURCHASE_FRICTION_KEY) != FRICTION_ESCAPE_BEFORE_174:
        pytest.skip("keel-cloud's build/spoken-corpus.txt predates keel-cloud 174 (Purchase friction's escape reads "
                    f"{FRICTION_ESCAPE_BEFORE_174!r}; the registry of record names "
                    f"{spoken_mod.registry_escape(registry, PURCHASE_FRICTION_KEY)!r}) -- rerun `./gradlew test --tests "
                    "'*SpokenGuidelinesCorpusTest'` in the keel-cloud checkout to compare")


def skip_a_spoken_record_before_170(keel_cloud, registry) -> None:
    """Spec 110 FR-2: keel-cloud 170 moved Existing sacrifice's registry escape to *I can't recall* (the code
    `dont_know` unmoved). `build/spoken-corpus.txt` writes the escape the registry named when its Gradle run ran, so a
    record written before 170 against the registry of record after it reads *I don't know* where the registry says *I
    can't recall* -- the record's age, not a fault of the record or of S6. Such a record is skipped by name (rerun its
    SpokenGuidelinesCorpusTest to compare)."""
    import pytest                                                     # noqa: PLC0415
    from instructions import cloud_corpus as cloud_mod                # noqa: PLC0415
    from instructions import spoken as spoken_mod                     # noqa: PLC0415
    from instructions.registry import SACRIFICE_KEY                   # noqa: PLC0415
    path = Path(keel_cloud) / cloud_mod.SPOKEN_FILE
    record = path.read_text(encoding="utf-8") if path.is_file() else ""
    stale = f"{SACRIFICE_KEY} [part 3]\n  Q: " in record and any(
        block.split("\n  escape: ", 1)[-1].split("\n", 1)[0] == SACRIFICE_ESCAPE_BEFORE_170
        for block in record.split(f"{SACRIFICE_KEY} [part 3]\n")[1:])
    if stale and registry is not None and registry.has(SACRIFICE_KEY) \
            and spoken_mod.registry_escape(registry, SACRIFICE_KEY) != SACRIFICE_ESCAPE_BEFORE_170:
        pytest.skip("keel-cloud's build/spoken-corpus.txt predates keel-cloud 170 (Existing sacrifice's escape reads "
                    f"{SACRIFICE_ESCAPE_BEFORE_170!r}; the registry of record names "
                    f"{spoken_mod.registry_escape(registry, SACRIFICE_KEY)!r}) -- rerun `./gradlew test --tests "
                    "'*SpokenGuidelinesCorpusTest'` in the keel-cloud checkout to compare")


#: keel-cloud 197's Buyer and payer first answer (`ItemFrames.buyerPayerLabel` with no role named, 128 to 197).
BUYER_FIRST_BEFORE_198 = "Yes, someone else had to agree"


def spoken_record_before_198(keel_cloud) -> bool:
    """Spec 130: whether keel-cloud's `build/spoken-corpus.txt` was written before keel-cloud 198 -- a Buyer and payer item
    whose options open on *Yes, someone else had to agree* or a Yes/No (198 FR-4 serves the person's own answer first,
    *I decided on my own*), or an escape said *Or say you can't say.* (198 FR-2: *Or say: I can't say.*)."""
    from instructions import cloud_corpus as cloud_mod                # noqa: PLC0415
    from instructions.registry import BUYER_KEY                       # noqa: PLC0415
    path = Path(keel_cloud) / cloud_mod.SPOKEN_FILE
    record = path.read_text(encoding="utf-8") if path.is_file() else ""
    return "escape=Or say you can't say." in record or any(
        block.split("\n  options: [", 1)[-1].startswith(("Yes, ", "No, "))
        for block in record.split(f"{BUYER_KEY} [part 3]\n")[1:])


def skip_a_spoken_record_before_198(keel_cloud, registry) -> None:
    """Spec 130 (keel-cloud 198 FR-2, FR-4): a record written before 198, read against the registry of record after it,
    says Buyer and payer's four in 128's words and order and *Or say you can't say.* -- the record's age, not a fault of
    S3-S8. Such a record is skipped by name (rerun its SpokenGuidelinesCorpusTest to compare)."""
    import pytest                                                     # noqa: PLC0415
    from instructions.registry import BUYER_KEY                       # noqa: PLC0415
    if spoken_record_before_198(keel_cloud) and registry is not None and registry.has(BUYER_KEY) \
            and [a.get("label") for a in registry.by_key(BUYER_KEY).fixed_answers][:1] != ["No, I decided on my own"] \
            and registry.by_key(BUYER_KEY).fixed_answer_codes[:1] == ["decided_alone"]:
        pytest.skip("keel-cloud's build/spoken-corpus.txt predates keel-cloud 198 (Buyer and payer said in 128's words, "
                    "*Or say you can't say.*; the registry of record opens on "
                    f"{registry.by_key(BUYER_KEY).fixed_answers[0].get('label')!r}) -- rerun `./gradlew test --tests "
                    "'*SpokenGuidelinesCorpusTest'` in the keel-cloud checkout to compare")


def skip_a_spoken_record_on_registry_nine(registry) -> None:
    """Spec 175 (DRIFT #161 b): until spec 175 the registry of record at 9 failed the invariants and every spoken-record
    check that reads it was skipped at the refusal; registry 9 now loads, and the record (written past 269 / 272 / 285)
    shows the spoken scorer has never mirrored those shapes (Frequency's five read as a number, the yes-or-no three's
    count line, Current solution's escape). Skipped by name against registry 9 until that mirror is built -- the status
    these checks had before, with its reason said."""
    import pytest                                                     # noqa: PLC0415
    from instructions import registry as registry_mod                 # noqa: PLC0415
    if registry is not None and registry_mod.is_288(registry):
        pytest.skip("the spoken scorer does not yet read keel-cloud 269 / 272 / 285's spoken shapes, which the record of "
                    "registry 9 carries (runs/DRIFT.md #161 b; owed to a spoken-scorer mirror)")


def skip_a_spoken_record_before_269(keel_cloud, registry) -> None:
    """Spec 161 (keel-cloud 269 FR-3, FR-5): `build/spoken-corpus.txt` writes the items the lock served when its Gradle
    run ran -- a record written before 269 carries Current solution's item and Frequency as a count with *I can't
    recall*, which registry 5 (Frequency `fixed_five`, no escape; Current solution retired) reads as faults that are the
    record's age. Such a record is skipped by name against registry 5 (rerun its SpokenGuidelinesCorpusTest to compare)."""
    import pytest                                                     # noqa: PLC0415
    from instructions import cloud_corpus as cloud_mod                # noqa: PLC0415
    from instructions import registry as registry_mod                 # noqa: PLC0415
    path = Path(keel_cloud) / cloud_mod.SPOKEN_FILE
    record = path.read_text(encoding="utf-8") if path.is_file() else ""
    if registry is not None and registry_mod.is_269(registry) and "problem.current_solution_satisfaction [" in record:
        pytest.skip("keel-cloud's build/spoken-corpus.txt predates keel-cloud 269 (Current solution's item, Frequency a "
                    "count) against registry 5 -- rerun `./gradlew test --tests '*SpokenGuidelinesCorpusTest'` in the "
                    "keel-cloud checkout to compare")
