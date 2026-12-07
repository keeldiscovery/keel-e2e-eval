"""Spec 182: the told scenarios, end to end -- the six scripted strangers and the judgement of what the founder's results
show after each one, as pure functions over what the cloud served (no stack, no browser: `tests/test_told_scenarios_182.py`
holds every rule here).

The case is the dock / transload case (back-test entry 12-transload: shipments at a cross-dock go out billed by the
declared size because nobody re-measures the pallet). The founder's study is told on Keel's door by
`evals/e2e_182_told_scenarios.py`; each stranger then answers the study's TEXT link on the wire, and after each one the
founder's results are read (`BriefFacts.problem.told`, `Overview.ways`, the stranger's own `InvitationDetail`) and kept
as a snapshot. A scenario is judged on the change its stranger made (the snapshot after it against the one before), so
what one stranger said is never credited to another, and nothing here reads a model's sentence word for word: the
checks are structure, counts, the guess flag and the stranger's own key noun inside the new item's words.

What the build under test serves (keel-cloud 323-328, contract 119-124; keel-web 325-327):
* one teller is enough -- a way, a pain or a limitation of their own said by ONE stranger is served with count 1
  (`ExperienceToldTheirs.count`, `ExperienceToldTopic.count`), the ways panel from one story;
* the story ask reads *Tell me when it was, how you did it, what got in your way, and what it cost you.* (325);
* Frequency is *How often do {event}?*, the clause model-written from what goes wrong (328) -- held loosely here;
* three follow-ups an interview (327, `InterviewService.MAX_FOLLOW_UPS`).
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any

SPEC = "182"
#: The back-test entry the founder's study is told from (keel-cloud `canon/designs/measured-beliefs/backtest/`).
ENTRY = "12-transload"
#: keel-cloud 327 FR-1: three whys an interview (two until contract 121).
MAX_FOLLOW_UPS = 3
#: keel-cloud 325 FR-1: the story ask, code's own sentence (`SpokenCap.STORY_ASK`) -- held by its parts, never whole.
STORY_ASK = "Tell me when it was, how you did it, what got in your way, and what it cost you."
STORY_ASK_PARTS = ("when it was", "how you did it", "what got in your way", "what it cost you")
#: keel-cloud 328: Frequency names what goes wrong -- on this case, shipments going out billed by the declared size.
#: Held by meaning, loosely: one of these stems in the served question.
FREQUENCY_FAILURE_STEMS = ("bill", "declar", "paperwork", "lading", "undercharg", "short", "oversiz", "bigger",
                           "true size", "wrong size", "re-measur", "remeasur")
FREQUENCY_OLD_FRAMES = ("how often does it happen", "when you get every shipment")

PROBLEM_FREQUENCY = "problem.frequency"
PROBLEM_IMPORTANCE = "problem.importance"
PROBLEM_PREVALENCE = "problem.prevalence"
FREQUENCY_CODES = ("every_time", "most_times", "about_half", "now_and_then", "never")
FREQUENCY_LABELS = ("Every time", "Most times", "About half the time", "Now and then", "Never")


# ------------------------------------------------------------------------------------------------ the founder's beats

#: keel-cloud 319 (contract 116): the founder's SEVEN beats, in their order -- 1 who; 2 the job and when; 3 today's way
#: (the steps); 4 what gets in the way (open until `done: true`); 5 the cost; 6 all of them or some; 7 the role's other
#: tasks (open until two rows or `done`). The case's words, after back-test entry 12-transload (its context, its
#: `current_solution.today`, its problem statement and the Importance rows after the founder's own).
FOUNDER_BEATS: dict[int, str] = {
    1: "Dock supervisors at LTL cross-dock terminals in the US.",
    2: "They need to get every shipment billed at its true size without slowing the dock, and it comes up every "
       "shift, when freight crosses the dock faster than anyone can measure it.",
    3: "They send a sample of shipments through the dimensioning station, the camera frame down by door one, and bill "
       "everything else by the size the shipper wrote on the bill of lading.",
    4: "Only a sample gets measured, maybe one pallet in ten. The billing goes off the size on the paperwork, and "
       "shippers round down. Getting a pallet to the station means a forklift hauling it across the dock and back, "
       "and on a busy night the crew stops sending freight to the station at all.",
    5: "Shipments go out billed short at the declared size, so the carrier undercharges and still gives up the "
       "trailer space.",
    6: "Just some of them: the ones at busy terminals that only measure a sample.",
    7: "Getting trailers loaded and out on time, and covering the doors with the crew on hand.",
}
#: The beats `next` keeps open until the founder closes them (`done: true`): the limitations and the other tasks.
OPEN_BEATS = (4, 7)
#: A beat's one clarifying `ask` is answered once with the beat's own words again (319: the way's ask on beat 3).
BEAT_ASK_ANSWER = {3: FOUNDER_BEATS[3]}


def next_beat(answer: dict | None) -> str:
    """The served `next` of a beat's answer -- a beat number as a string, or `check` for the boxes."""
    return str((answer or {}).get("next") or "")


# ------------------------------------------------------------------------------------------------ the six strangers

@dataclass(frozen=True)
class Stranger:
    """One scripted stranger: who, the scenario, what they type, and what they pick. `importance` is `own` (the
    founder's own row first, then another), `rivals` (two rows that are not the own row) or `none` (*None of these*);
    `whys` their typed answer to each follow-up by rung; `keys` the stems one of which the new item's words must hold."""
    n: int
    key: str
    scenario: str
    name: str
    story: str
    frequency: str
    importance: str
    whys: dict = field(default_factory=dict)
    keys: tuple = ()
    expect: str = ""


#: The six, in the order they answer. Each sounds like a dock supervisor at an LTL cross-dock; every story but the
#: fifth is anchored to ONE dated occasion.
STRANGERS: tuple[Stranger, ...] = (
    Stranger(
        1, "reinforce", "Reinforce", "Marcus Bell",
        "Last Tuesday, second shift, the 1st. We ran maybe one pallet in ten through the dimensioner down at door one and "
        "billed everything else off the bill of lading, same as every night. Every skid I sent meant a forklift hauling "
        "it clear across the dock and back, so the doors backed up, and by nine we just stopped sending freight to the "
        "frame. Most of it went out billed at whatever the shipper declared, so we billed it short and gave away trailer "
        "space we never got paid for.",
        "most_times", "own",
        whys={},
        expect="counted (not a guess), the founder's way count rises, no new topic, way or pain of theirs"),
    Stranger(
        2, "new-limitation", "New limitation", "Rosa Delgado",
        "Thursday night, the 3rd. I sent a handful of skids through the frame at door one and billed the rest off the "
        "paperwork like always. One shipper's pallet was declared at four feet and it was way taller than that, and when "
        "I went to rebill it there was no photo and no record of what that pallet looked like when it left our dock, so "
        "I had nothing to show them. We billed it at the declared size and ate the difference.",
        "every_time", "own",
        whys={},
        keys=("photo", "record", "picture", "evidence", "proof"),
        expect="a limitation of their own: new limitations found 1 or more, a topic of theirs holding their words, count 1"),
    Stranger(
        3, "new-pain", "New cost / pain", "Teresa Okafor",
        "Monday the 23rd of November, day shift. We measured a sample at the dimensioner and billed the rest by the bill of "
        "lading. One we did catch got rebilled higher, and three weeks later the customer disputed the charge, it went "
        "back and forth with their freight payment people, and in the end we issued them a credit for the whole "
        "correction. Hours of my time on the phone for nothing.",
        "now_and_then", "own",
        whys={PROBLEM_FREQUENCY: "On a slow night we can send more through the frame, so less goes out on the paperwork."},
        keys=("credit", "disput", "rebill", "refund", "phone"),
        expect="a pain of their own: a new pain row, count 1, holding their words"),
    Stranger(
        4, "new-way", "New way", "Dwayne Pruitt",
        "Last Wednesday, the 2nd, second shift. We don't go by the paperwork at all. There's a dimensioner at door twelve "
        "only, so whatever crosses near twelve gets cubed there, and everything else my guys size up by eye and write the "
        "size on the label themselves. The far doors got slammed and nobody walked freight down to twelve, so a lot of it "
        "went out sized by eye and billed short.",
        "most_times", "own",
        whys={},
        keys=("eye", "dimensioner", "twelve", "door 12", "label"),
        expect="another way: an extra line under How they do it today, count 1 (1 of N said this way); still asked "
               "Frequency, and the Frequency question names what goes wrong"),
    Stranger(
        5, "general", "General answer", "Hamid Rahimi",
        "It happens all the time. We usually run what we can through the frame and the rest goes on whatever the shipper "
        "wrote. On busy nights it's worse. That's just how cross-docks work, every terminal I've been at does it the same.",
        "every_time", "own",
        whys={},
        expect="a generalisation, no occasion: marked a guess and set aside from every count"),
    Stranger(
        6, "follow-up", "Follow-up", "Angela Moretti",
        "Friday the 4th, night shift. A few skids through the frame at door one and the rest billed off the bill of lading. "
        "The forklift run to the frame backed up two doors, so we quit sending freight down there by midnight, and the "
        "oversized stuff went out billed at the declared size.",
        "every_time", "none",
        whys={PROBLEM_IMPORTANCE: "Honestly, getting the shippers to put the right size on the paperwork the first time, "
                                  "so I'm not chasing corrections all week.",
              PROBLEM_FREQUENCY: "It depends how slammed the doors are.",
              PROBLEM_PREVALENCE: "We measure what we can."},
        expect="a thin Importance answer (None of these): Keel asks a follow-up, it is answered and recorded; no more "
               "than three follow-ups in the interview"),
)

SCENARIO_KEYS = tuple(s.key for s in STRANGERS)


def by_key(key: str) -> Stranger:
    return next(s for s in STRANGERS if s.key == key)


# ------------------------------------------------------------------------------------------------ the served interview

def _bare(text: Any) -> str:
    return " ".join(re.sub(r"[^a-z0-9' ]+", " ", str(text or "").lower()).split())


def item_of(interview: dict | None, dimension: str) -> dict:
    return next((i for p in (interview or {}).get("parts") or [] for i in p.get("items") or []
                 if i.get("dimension") == dimension), {})


def strings_in(value: Any) -> list[str]:
    """Every string anywhere in a served document, in order (the story ask is found where it is served, by its words)."""
    out: list[str] = []
    if isinstance(value, str):
        out.append(value)
    elif isinstance(value, dict):
        for v in value.values():
            out.extend(strings_in(v))
    elif isinstance(value, list):
        for v in value:
            out.extend(strings_in(v))
    return out


def story_ask_served(interview: dict | None) -> str | None:
    """The served sentence that holds the story ask's four parts (keel-cloud 325), or None."""
    for text in strings_in(interview):
        bare = _bare(text)
        if all(_bare(p) in bare for p in STORY_ASK_PARTS):
            return text
    return None


#: keel-cloud 336 (the story ask's first sentence grammatical): never an article after "last" ("your last a shift").
STORY_ASK_BROKEN = re.compile(r"\blast\s+(a|an|the)\s", re.IGNORECASE)


def story_ask_faults(ask: str | None) -> list[str]:
    if ask is None:
        return ["no story ask served"]
    return ["an article after 'last' (\"your last a ...\")"] if STORY_ASK_BROKEN.search(ask) else []


def frequency_question(interview: dict | None) -> str | None:
    q = item_of(interview, PROBLEM_FREQUENCY).get("question")
    return str(q) if q else None


def frequency_faults(question: str | None) -> list[str]:
    """keel-cloud 324 / 328, held loosely: one question, *How often ...?*, naming what goes wrong (a stem of
    `FREQUENCY_FAILURE_STEMS`), never 269's frame nor the job said as a goal."""
    if not question:
        return ["no Frequency question served"]
    faults = []
    bare = _bare(question)
    if not bare.startswith("how often"):
        faults.append("does not open on 'How often'")
    if not question.strip().endswith("?"):
        faults.append("does not end on a question mark")
    if any(old in bare for old in FREQUENCY_OLD_FRAMES):
        faults.append("the old frame (spec 269's 'how often does it happen' / the job as a goal)")
    if not any(stem in bare for stem in FREQUENCY_FAILURE_STEMS):
        faults.append("names no failure (no billing / declared size / paperwork word)")
    return faults


def option_id(item: dict, *, label: str | None = None, index: int | None = None) -> str | None:
    for i, o in enumerate(item.get("options") or []):
        if label is not None and _bare(o.get("label")) == _bare(label):
            return o.get("optionId")
        if index is not None and i == index:
            return o.get("optionId")
    return None


def own_option(item: dict, own_label: str | None, other_tasks: list[str]) -> str | None:
    """Importance's own row (the wire marks none): the row labelled as the review's own, else the one row that is not
    among the story's other tasks."""
    options = item.get("options") or []
    if own_label:
        found = next((o for o in options if _bare(o.get("label")) == _bare(own_label)), None)
        if found:
            return found.get("optionId")
    others = {_bare(t) for t in other_tasks or []}
    rest = [o for o in options if _bare(o.get("label")) not in others]
    return rest[0].get("optionId") if len(rest) == 1 else None


def answers_for(stranger: Stranger, interview: dict, *, own_label: str | None, other_tasks: list[str]) -> list[dict]:
    """The stranger's `ItemAnswer`s: Frequency's one of five (by label, else its place), then Importance."""
    out: list[dict] = []
    freq = item_of(interview, PROBLEM_FREQUENCY)
    if freq:
        i = FREQUENCY_CODES.index(stranger.frequency)
        oid = option_id(freq, label=FREQUENCY_LABELS[i]) or option_id(freq, index=i)
        out.append({"itemId": freq.get("itemId"), "optionIds": [oid]})
    imp = item_of(interview, PROBLEM_IMPORTANCE)
    if imp:
        if stranger.importance == "none":
            escape = (imp.get("escape") or {}).get("code") or "none_of_these"
            out.append({"itemId": imp.get("itemId"), "chip": escape})
        else:
            mine = own_option(imp, own_label, other_tasks)
            ids = [o.get("optionId") for o in imp.get("options") or []]
            rivals = [x for x in ids if x != mine]
            picks = ([mine] + rivals[:1]) if (stranger.importance == "own" and mine) else rivals[:2]
            out.append({"itemId": imp.get("itemId"), "optionIds": picks})
    return out


def response_body(stranger: Stranger, answers: list[dict], whys: list[dict]) -> dict:
    """`InterviewResponse` as a typed TEXT answer: the gate's Yes, the story, the answers, each follow-up served answered
    in the stranger's words (`TYPED`)."""
    body: dict = {"format": "TEXT", "recency": True, "story": stranger.story, "answers": answers}
    if whys:
        body["followUps"] = [{"dimension": w["dimension"], "text": why_answer(stranger, w["dimension"]),
                              "how": "TYPED"} for w in whys]
    return body


def why_answer(stranger: Stranger, dimension: str) -> str:
    return stranger.whys.get(dimension) or "It depends on the night and how busy the doors are."


# ------------------------------------------------------------------------------------------------ the founder's results

def told_of(standings: dict | None) -> dict:
    return ((((standings or {}).get("facts") or {}).get("problem") or {}).get("told")) or {}


def snapshot(standings: dict | None, overview: dict | None, detail: dict | None) -> dict:
    """What the founder's results show at one moment, reduced to what the scenarios judge: the told card's counts and
    rows, the ways panel, and the last stranger's own reading (their boxes, the anchoring, the follow-ups)."""
    told = told_of(standings)
    way = told.get("way") or {}
    limits = told.get("limits") or {}
    pain = told.get("pain") or {}
    ways = (overview or {}).get("ways") or {}
    interview = (detail or {}).get("interview") or {}
    return {
        "told_present": bool(told),
        "tellers": int(told.get("tellers") or 0),
        "guessed": int(told.get("guessed") or 0),
        "way_yours": int(((way.get("yours") or {}).get("count")) or 0),
        "way_theirs": [{"label": r.get("label"), "count": r.get("count"), "words": list(r.get("words") or [])}
                       for r in way.get("theirs") or []],
        "limits_yours": [{"k": r.get("k"), "count": r.get("count"), "heading": r.get("heading")}
                         for r in limits.get("yours") or []],
        "limits_theirs": [{"topicId": r.get("topicId"), "heading": r.get("heading"), "count": r.get("count"),
                           "phrasings": list(r.get("phrasings") or []), "definition": r.get("definition")}
                          for r in limits.get("theirs") or []],
        "candidates": [{"words": r.get("words"), "count": r.get("count")} for r in limits.get("candidates") or []],
        "pain_yours": int(((pain.get("yours") or {}).get("count")) or 0),
        "pain_theirs": [{"label": r.get("label"), "count": r.get("count"), "words": list(r.get("words") or [])}
                        for r in pain.get("theirs") or []],
        "ways_state": ways.get("state"),
        "ways_read": ways.get("read"),
        "ways_groups": [{"label": g.get("label"), "count": g.get("count"), "founders": bool(g.get("founders"))}
                        for g in ways.get("groups") or []],
        "anchoring": interview.get("anchoring"),
        "experience": (detail or {}).get("experience"),
        "follow_ups": [{"dimension": f.get("dimension"), "question": f.get("question"), "text": f.get("text")}
                       for f in interview.get("followUps") or []],
        "items": [{"dimension": i.get("dimension"), "question": i.get("question"), "answer": i.get("answer")}
                  for i in interview.get("items") or []],
    }


def empty_snapshot() -> dict:
    return snapshot({}, {}, {})


def settled(standings: dict | None, overview: dict | None, detail: dict | None, before: dict | None = None) -> list[str]:
    """What is still being read, by name (empty once settled): the stranger's anchoring and boxes, the ways, the
    topics' candidates, an Insights line grouping -- and, given the snapshot `before` this stranger, the told card not
    yet counting them (one more teller for an anchored story, one more guess for a guessed one). The run on staging
    `1841d52` (2026-12-07 00:4x UTC) read the new-pain stranger's boxes on their record 6.5 s after the answer while the
    told card had not added them yet: they landed on the next stranger's snapshot."""
    waiting = []
    told_now = told_of(standings)
    if before is not None and (detail or {}).get("interview"):
        anchoring = ((detail or {}).get("interview") or {}).get("anchoring")
        if anchoring == "ANCHORED" and int(told_now.get("tellers") or 0) <= int(before.get("tellers") or 0):
            waiting.append("the told card not yet counting this teller")
        if anchoring == "GUESSED" and int(told_now.get("guessed") or 0) <= int(before.get("guessed") or 0):
            waiting.append("the told card not yet counting this guess")
    interview = (detail or {}).get("interview") or {}
    if not interview:
        waiting.append("the response not on the detail yet")
    elif interview.get("anchoring") is None:
        waiting.append("the anchoring (INTERPRET)")
    elif interview.get("anchoring") == "ANCHORED" and (detail or {}).get("experience") is None:
        waiting.append("the boxes (EXPERIENCE_READ)")
    told = told_of(standings)
    if interview.get("anchoring") == "ANCHORED" and not told:
        waiting.append("the told card")
    if ((overview or {}).get("ways") or {}).get("state") == "GROUPING":
        waiting.append("the ways (GROUPING)")
    if (told.get("limits") or {}).get("candidates"):
        waiting.append("limitations of their own not yet on a topic (TOPIC_CANDIDATES)")
    grouping = [i.get("dimension") for i in (standings or {}).get("insights") or [] if i.get("state") == "GROUPING"]
    if grouping:
        waiting.append(f"Insights grouping {grouping}")
    return waiting


def counted(standings: dict | None, detail: dict | None, before: dict | None) -> bool:
    """The told card counts this stranger: their anchoring read and one more teller (ANCHORED) or one more guess
    (GUESSED) than in `before`."""
    anchoring = ((detail or {}).get("interview") or {}).get("anchoring")
    told = told_of(standings)
    b = before or {}
    if anchoring == "ANCHORED":
        return int(told.get("tellers") or 0) > int(b.get("tellers") or 0)
    if anchoring == "GUESSED":
        return int(told.get("guessed") or 0) > int(b.get("guessed") or 0)
    return False


def holds_key(words: list[str] | str | None, keys: tuple) -> bool:
    text = _bare(" ".join(words) if isinstance(words, list) else words)
    return any(_bare(k) in text for k in keys)


def _new_rows(before: list[dict], after: list[dict], name: str) -> list[dict]:
    """The rows `after` holds that `before` did not (by `name`), or whose count rose."""
    old = {str(r.get(name)): int(r.get("count") or 0) for r in before}
    return [r for r in after if str(r.get(name)) not in old or int(r.get("count") or 0) > old[str(r.get(name))]]


@dataclass
class Check:
    what: str
    ok: bool
    served: Any = None
    expected: Any = None


@dataclass
class Verdict:
    key: str
    scenario: str
    checks: list[Check] = field(default_factory=list)
    error: str | None = None

    @property
    def passed(self) -> bool:
        return self.error is None and bool(self.checks) and all(c.ok for c in self.checks)

    def add(self, what: str, ok: bool, served: Any = None, expected: Any = None) -> None:
        self.checks.append(Check(what, bool(ok), served, expected))


def boxes(after: dict) -> dict:
    return after.get("experience") or {}


def judge(stranger: Stranger, before: dict, after: dict, walk: dict) -> Verdict:
    """One scenario judged on the change its stranger made (`before` -> `after`) and on their own walk (`walk`: the
    response's status, the whys served, the served Frequency question)."""
    v = Verdict(stranger.key, stranger.scenario)
    v.add("the response taken (201)", walk.get("status") == 201, walk.get("status"), 201)
    b = boxes(after)
    guessed_rose = after["guessed"] - before["guessed"]
    tellers_rose = after["tellers"] - before["tellers"]
    if stranger.key == "general":
        v.add("read as a guess: anchoring GUESSED", after["anchoring"] == "GUESSED", after["anchoring"], "GUESSED")
        v.add("the told card's guessed rose by 1", guessed_rose == 1, guessed_rose, 1)
        v.add("set aside from every count: tellers unchanged", tellers_rose == 0, tellers_rose, 0)
        v.add("no row moved: the founder's way, limitations and pain counts unchanged",
              after["way_yours"] == before["way_yours"] and after["pain_yours"] == before["pain_yours"]
              and [r["count"] for r in after["limits_yours"]] == [r["count"] for r in before["limits_yours"]]
              or not before["told_present"],
              {"way": after["way_yours"], "pain": after["pain_yours"],
               "limits": [r["count"] for r in after["limits_yours"]]},
              {"way": before["way_yours"], "pain": before["pain_yours"],
               "limits": [r["count"] for r in before["limits_yours"]]})
        v.add("no new row of theirs (ways, topics, pains)",
              not _new_rows(before["way_theirs"], after["way_theirs"], "label")
              and not _new_rows(before["limits_theirs"], after["limits_theirs"], "topicId")
              and not _new_rows(before["pain_theirs"], after["pain_theirs"], "label"),
              {"way": after["way_theirs"], "limits": after["limits_theirs"], "pain": after["pain_theirs"]})
        return v
    v.add("counted, not a guess: anchoring ANCHORED", after["anchoring"] == "ANCHORED", after["anchoring"], "ANCHORED")
    v.add("the boxes read and not guessed", bool(b) and b.get("guessed") is False,
          {k: b.get(k) for k in ("way", "wayMatch", "limitsHit", "ownLimits", "pain", "painMatch", "guessed")}
          if b else None)
    v.add("one more teller on the told card", tellers_rose == 1, tellers_rose, 1)
    v.add("the guessed count unchanged", guessed_rose == 0, guessed_rose, 0)
    new_ways = _new_rows(before["way_theirs"], after["way_theirs"], "label")
    new_topics = _new_rows(before["limits_theirs"], after["limits_theirs"], "topicId")
    new_pains = _new_rows(before["pain_theirs"], after["pain_theirs"], "label")
    if stranger.key in ("reinforce", "follow-up"):
        v.add("the way read as the founder's (wayMatch same)", b.get("wayMatch") == "same", b.get("way"), "same")
        v.add("the founder's way count rose by 1", after["way_yours"] - before["way_yours"] == 1,
              after["way_yours"], before["way_yours"] + 1)
        if stranger.key == "reinforce":
            v.add("hits the founder's limitations (limitsHit not empty)", bool(b.get("limitsHit")), b.get("limitsHit"))
            v.add("the same cost: painMatch same and the founder's pain count rose",
                  b.get("painMatch") == "same" and after["pain_yours"] - before["pain_yours"] == 1,
                  {"pain": b.get("pain"), "painMatch": b.get("painMatch"), "count": after["pain_yours"]},
                  {"painMatch": "same", "count": before["pain_yours"] + 1})
            v.add("no new topic, way or pain of theirs", not (new_ways or new_topics or new_pains),
                  {"ways": new_ways, "topics": new_topics, "pains": new_pains}, "none")
        else:
            imp = [f for f in after["follow_ups"] if f["dimension"] == PROBLEM_IMPORTANCE]
            whys = walk.get("whys") or []
            v.add("Keel asked the Importance follow-up on the wire",
                  any(w.get("dimension") == PROBLEM_IMPORTANCE for w in whys), [w.get("dimension") for w in whys])
            v.add("the Importance follow-up recorded with the stranger's words",
                  bool(imp) and holds_key(imp[0].get("text"), ("paperwork", "right size", "shippers")),
                  imp, why_answer(stranger, PROBLEM_IMPORTANCE))
            v.add(f"no more than {MAX_FOLLOW_UPS} follow-ups asked and recorded",
                  len(whys) <= MAX_FOLLOW_UPS and len(after["follow_ups"]) <= MAX_FOLLOW_UPS,
                  {"asked": len(whys), "recorded": len(after["follow_ups"])}, f"<= {MAX_FOLLOW_UPS}")
    elif stranger.key == "new-limitation":
        v.add("the way read as the founder's (wayMatch same)", b.get("wayMatch") == "same", b.get("way"), "same")
        v.add("a limitation of their own read, holding their key noun",
              any(holds_key(x, stranger.keys) for x in b.get("ownLimits") or []), b.get("ownLimits"), stranger.keys)
        found = [t for t in new_topics if holds_key(t["phrasings"] + [t.get("heading") or "",
                                                                       t.get("definition") or ""], stranger.keys)]
        v.add("new limitations found: 1 or more, a topic of theirs with their words inside, count 1",
              len(after["limits_theirs"]) >= 1 and bool(found) and found[0]["count"] == 1,
              found or after["limits_theirs"] or after["candidates"], {"count": 1, "words hold one of": stranger.keys})
    elif stranger.key == "new-pain":
        v.add("the way read as the founder's (wayMatch same)", b.get("wayMatch") == "same", b.get("way"), "same")
        v.add("a pain of their own read (painMatch differs)", b.get("painMatch") == "differs",
              {"pain": b.get("pain"), "painMatch": b.get("painMatch")}, "differs")
        found = [r for r in new_pains if holds_key(r["words"] + [r.get("label") or ""], stranger.keys)]
        v.add("a new pain row of theirs, count 1, holding their words", bool(found) and found[0]["count"] == 1,
              found or after["pain_theirs"], {"count": 1, "words hold one of": stranger.keys})
    elif stranger.key == "new-way":
        v.add("another way read (wayMatch differs)", b.get("wayMatch") == "differs",
              {"way": b.get("way"), "wayMatch": b.get("wayMatch")}, "differs")
        found = [r for r in new_ways if holds_key(r["words"] + [r.get("label") or ""], stranger.keys)]
        v.add("an extra line of theirs under How they do it today, count 1", bool(found) and found[0]["count"] == 1,
              found or after["way_theirs"], {"count": 1, "words hold one of": stranger.keys})
        panel = [g for g in after["ways_groups"] if not g["founders"] and g["label"] != "ON_THEIR_OWN"]
        v.add("the ways panel serves it: a group not the founder's, count 1 of the stories read",
              any(g["count"] == 1 for g in panel) and bool(after["ways_read"]),
              {"state": after["ways_state"], "read": after["ways_read"], "groups": after["ways_groups"]},
              "1 of N")
        freq_row = [i for i in after["items"] if i["dimension"] == PROBLEM_FREQUENCY]
        v.add("still asked Frequency: the answer stored on their record", bool(freq_row) and bool(freq_row[0]["answer"]),
              freq_row)
        faults = frequency_faults(walk.get("frequency_question"))
        v.add("the Frequency question names what goes wrong", not faults, walk.get("frequency_question"),
              f"How often ...? naming one of {FREQUENCY_FAILURE_STEMS[:6]} ...; faults: {faults}")
    return v


def link_checks(interview: dict | None) -> list[Check]:
    """What every stranger is served on the TEXT link (read once, on the first): the story ask (325), Frequency (328)."""
    ask = story_ask_served(interview)
    q = frequency_question(interview)
    return [Check("the story ask: 'Tell me when it was, how you did it, what got in your way, and what it cost you.'",
                  ask is not None, ask, STORY_ASK),
            Check("the story ask's first sentence is grammatical (keel-cloud 336: never 'your last a ...')",
                  not story_ask_faults(ask), ask, story_ask_faults(ask)),
            Check("the Frequency question names what goes wrong", not frequency_faults(q), q, frequency_faults(q))]


# ------------------------------------------------------------------------------------------------ the report

def _quote(value: Any, n: int = 400) -> str:
    import json as _json
    text = value if isinstance(value, str) else _json.dumps(value, ensure_ascii=False, default=str)
    return text if len(text) <= n else text[:n] + " ..."


def report_markdown(meta: dict, verdicts: list[Verdict], link: list[Check], lags: list[dict] | None = None) -> str:
    lines = [f"# Spec 182 -- the told scenarios, end to end ({meta.get('started', '?')})", "",
             f"- Profile: `{meta.get('profile')}` · web {meta.get('web_url')} · project `{meta.get('project_id')}`",
             f"- Founder: `{meta.get('founder')}` (Keel's door: aiPath {meta.get('aiPath')})",
             f"- Credits: {meta.get('credits_before')} at sign-up -> {meta.get('credits_after')} at the end",
             f"- Wall clock: {meta.get('seconds')} s · eval `{meta.get('eval')}`", "",
             "## The link (served to every stranger)", ""]
    for c in link:
        lines.append(f"- {'PASS' if c.ok else 'FAIL'} -- {c.what}: served *{_quote(c.served, 300)}*")
    lines += ["", "## The six", "", "| # | Scenario | Result | What failed (served vs expected) |", "|---|---|---|---|"]
    for i, v in enumerate(verdicts, 1):
        bad = [c for c in v.checks if not c.ok]
        why = v.error or "; ".join(f"{c.what}: served {_quote(c.served, 200)} vs {_quote(c.expected, 120)}" for c in bad)
        lines.append(f"| {i} | {v.scenario} | {'PASS' if v.passed else 'FAIL'} | {why.replace('|', '/') or '--'} |")
    lines += [""]
    if lags:
        lines += ["## How long the told card took to count each stranger", "",
                  "Seconds from the answer taken (201) to the told card counting them (one more teller, or one more "
                  "guess), read every second; and to everything settled (the ways, the topics, Insights).", "",
                  "| Scenario | Counted after (s) | Settled after (s) |", "|---|---|---|"]
        lines += [f"| {x.get('scenario')} | {x.get('counted_s') if x.get('counted_s') is not None else 'never'} | "
                  f"{x.get('settled_s')} |" for x in lags]
        lines += [""]
    for v in verdicts:
        lines += [f"### {v.scenario} ({'PASS' if v.passed else 'FAIL'})", ""]
        if v.error:
            lines.append(f"- ERROR: {v.error}")
        for c in v.checks:
            lines.append(f"- {'ok' if c.ok else 'FAIL'} -- {c.what}: served {_quote(c.served)}"
                         + (f" (expected {_quote(c.expected, 200)})" if not c.ok and c.expected is not None else ""))
        lines.append("")
    return "\n".join(lines) + "\n"
