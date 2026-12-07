"""Spec 182 amendment (keel-cloud 334, contract 125): the Insights card's topics -- *what is not working, by topic* --
read on the live study after the six strangers and judged by plain rules, then two more strangers on the Importance
card: one whose reason is an existing topic's (it must JOIN it: the same name and sentence, count + 1) and one whose
reason is new (a NEW topic, every earlier topic's name and sentence unchanged -- 334 FR-2a, the topics persist).

Pure functions over what the cloud served (`StandingsView.insights[].notWorking[]`, `InsightTopic`): no stack, no
browser (`tests/test_insight_topics_182.py`). The judging rules restate 334 FR-1 / FR-3 at the level a reader can hold
without the model: the name a short noun phrase (1 to 8 words, no digit), `what` ONE sentence ending in a full stop, at
most 25 words, no advice and no word to the founder (W3's words), no number its people did not say (W4), a word shared
with its people's words (W5); every topic traceable to a quote; nobody in a topic who was not counted against.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any

from evals import told_scenarios as tsc

#: keel-cloud 334 FR-3 W3: no advice, no recommendation, no word to the founder.
ADVICE_WORDS = ("should", "ought", "recommend", "suggest", "advise", "consider", "make sure", "try to", "it would help",
                "would be better", "next step", "founder", "keel", "you", "your")
NAME_MAX_WORDS = 8
WHAT_MAX_WORDS = 25
#: Words too common to tie a sentence to its quotes (W5 is read on the rest).
STOP = {"the", "a", "an", "and", "or", "of", "to", "in", "on", "at", "for", "is", "are", "it", "they", "them", "their",
        "so", "that", "this", "with", "by", "be", "was", "were", "not", "no", "i", "we", "our", "my", "me", "as", "from",
        "all", "get", "gets", "getting", "what", "would", "most", "like", "made", "easier"}
#: How long the reading is given after the last answer (the cloud: 10-30 s per dimension).
GROUPING_WAIT_S = 180

#: The two strangers of the join / new check, both on Importance (*None of these*, then their reason): the first gives
#: the follow-up stranger's reason in other words, the second a reason nobody gave.
JOIN = tsc.Stranger(
    7, "join", "Joins a topic", "Luis Ortega",
    "Tuesday the 1st, night shift. A handful of skids went through the frame at door one and the rest got billed off "
    "the bill of lading. The forklift trips to the frame backed up the doors, so we stopped sending freight there by "
    "ten, and the big stuff went out at the declared size.",
    "every_time", "none",
    whys={tsc.PROBLEM_IMPORTANCE: "Getting the shippers to write the real size on the bill of lading in the first "
                                  "place, so we're not stuck chasing corrections."},
    expect="joins the existing Importance topic: the same name and sentence, count + 1")
NEW = tsc.Stranger(
    8, "new", "Makes a new topic", "Priya Natarajan",
    "Thursday the 3rd, second shift. We sent maybe one skid in ten through the dimensioner at door one and billed the "
    "rest off the paperwork. Hauling freight down to the frame tied up a forklift and the doors backed up, so most of "
    "it went out at whatever the shipper declared.",
    "every_time", "none",
    whys={tsc.PROBLEM_IMPORTANCE: "Getting the yard driver to spot the empty trailers at the right doors before the "
                                  "shift starts, instead of hunting for them all night."},
    expect="a new Importance topic; every earlier topic keeps its exact name and sentence")


def _words(text: Any) -> list[str]:
    return re.findall(r"[a-z0-9']+", str(text or "").lower())


def _numbers(text: Any) -> set[str]:
    return set(re.findall(r"\d+(?:[.,]\d+)?", str(text or "")))


def insights_of(standings: dict | None) -> list[dict]:
    return list((standings or {}).get("insights") or [])


def grouping(standings: dict | None) -> list[str]:
    """The dimensions still being read (state GROUPING)."""
    return [i.get("dimension") for i in insights_of(standings) if i.get("state") == "GROUPING"]


def placed(standings: dict | None, dimension: str, quote: str) -> bool:
    """keel-cloud 334 FR-2a: while a new answer is read the card serves its topics as they stand (state GROUPED), so
    the reading of one answer is done only once its words are in a topic of the card -- or the card fell to RAW.
    Staging `ba63585` (2026-12-06 23:5x ET) served the new stranger's card GROUPED without them for seconds."""
    card = next((i for i in insights_of(standings) if i.get("dimension") == dimension), {})
    if card.get("state") == "RAW":
        return True
    return any(p.get("text") == quote for t in card.get("notWorking") or [] for p in t.get("people") or [])


def topic_record(t: dict) -> dict:
    return {"name": t.get("name"), "what": t.get("what"), "count": t.get("count"), "of": t.get("of"),
            "source": t.get("source"),
            "people": [{"name": p.get("name"), "text": p.get("text"), "option": p.get("option"), "side": p.get("side")}
                       for p in t.get("people") or []]}


def cards(standings: dict | None) -> list[dict]:
    """Per dimension, verbatim: status, state and each topic (the report's table)."""
    return [{"dimension": i.get("dimension"), "status": i.get("status"), "state": i.get("state"),
             "topics": [topic_record(t) for t in i.get("notWorking") or []]} for i in insights_of(standings)]


def topic_faults(topic: dict) -> list[str]:
    """334's rules a reader can hold on one WORDS topic (an ANSWERS group has no sentence: only the side rule)."""
    faults = []
    people = topic.get("people") or []
    if not people:
        faults.append("no people: the topic is traceable to no quote")
    not_against = [p.get("name") for p in people if p.get("side") != "AGAINST"]
    if not_against:
        faults.append(f"someone not counted against is in it: {not_against}")
    if topic.get("source") != "WORDS":
        return faults
    name = str(topic.get("name") or "").strip()
    n_words = len(_words(name))
    if not 1 <= n_words <= NAME_MAX_WORDS:
        faults.append(f"the name is {n_words} words (1 to {NAME_MAX_WORDS})")
    if re.search(r"\d", name):
        faults.append("the name holds a number")
    if name.endswith((".", "?", "!")):
        faults.append("the name is a sentence, not a noun phrase")
    what = str(topic.get("what") or "").strip()
    if not what:
        faults.append("no sentence (`what`)")
        return faults
    if not what.endswith(".") or "?" in what or len(re.findall(r"[.!?](?:\s|$)", what)) != 1:
        faults.append("`what` is not ONE sentence ending in a full stop")
    if len(_words(what)) > WHAT_MAX_WORDS:
        faults.append(f"`what` is {len(_words(what))} words (at most {WHAT_MAX_WORDS})")
    lowered = " " + " ".join(_words(what)) + " "
    advice = [w for w in ADVICE_WORDS if f" {w} " in lowered]
    if advice:
        faults.append(f"`what` advises or speaks to the founder: {advice}")
    said = " ".join(str(p.get("text") or "") for p in people)
    extra = _numbers(what) - _numbers(said)
    if extra:
        faults.append(f"`what` holds a number nobody said: {sorted(extra)}")
    content = {w for w in _words(said) if w not in STOP}
    if not content & {w for w in _words(what) if w not in STOP}:
        faults.append("`what` shares no word with its people's words")
    if not content & {w for w in _words(name) if w not in STOP}:
        faults.append("the name shares no word with its people's words")
    return faults


def card_faults(card: dict) -> list[dict]:
    return [{"name": t.get("name"), "faults": f} for t in card.get("topics") or [] if (f := topic_faults(t))]


def importance(standings: dict | None) -> dict:
    return next((c for c in cards(standings) if c["dimension"] == tsc.PROBLEM_IMPORTANCE), {})


def _key(t: dict) -> tuple:
    return (t.get("name"), t.get("what"))


@dataclass
class JoinNew:
    checks: list = field(default_factory=list)

    @property
    def passed(self) -> bool:
        return bool(self.checks) and all(ok for _, ok, _ in self.checks)

    def add(self, what: str, ok: bool, served: Any = None) -> None:
        self.checks.append((what, bool(ok), served))


def judge_join(before: dict, after: dict, quote: str) -> JoinNew:
    """The join stranger: the topic holding their words is one that was there (the same name and sentence), its count
    one more, and no topic was added."""
    v = JoinNew()
    old = {_key(t): t for t in before.get("topics") or []}
    holding = [t for t in after.get("topics") or [] if any(p.get("text") == quote for p in t.get("people") or [])]
    v.add("their words are in a topic", bool(holding), [topic_record(t) for t in holding])
    joined = [t for t in holding if _key(t) in old]
    v.add("JOINED an existing topic: the same name and sentence", bool(joined),
          {"holding": [_key(t) for t in holding], "existing": list(old)})
    v.add("its count rose by 1", bool(joined) and joined[0].get("count") == (old[_key(joined[0])].get("count") or 0) + 1,
          [(t.get("name"), old.get(_key(t), {}).get("count"), t.get("count")) for t in joined])
    v.add("no topic added", len(after.get("topics") or []) == len(before.get("topics") or []),
          [t.get("name") for t in after.get("topics") or []])
    return v


def judge_new(before: dict, after: dict, quote: str) -> JoinNew:
    """The new stranger: their words make a topic that was not there, count 1, and every earlier topic keeps its exact
    name and sentence."""
    v = JoinNew()
    old = {_key(t) for t in before.get("topics") or []}
    now = {_key(t) for t in after.get("topics") or []}
    holding = [t for t in after.get("topics") or [] if any(p.get("text") == quote for p in t.get("people") or [])]
    v.add("their words are in a topic", bool(holding), [topic_record(t) for t in holding])
    v.add("a NEW topic, count 1", any(_key(t) not in old and t.get("count") == 1 for t in holding),
          [(t.get("name"), t.get("what"), t.get("count")) for t in holding])
    v.add("every earlier topic kept its exact name and sentence", old <= now, sorted(old - now, key=str))
    return v


def _card_lines(card: dict) -> list[str]:
    lines = [f"- **{card.get('dimension')}** -- status `{card.get('status')}`, state `{card.get('state')}`, "
             f"{len(card.get('topics') or [])} topic(s)"]
    for t in card.get("topics") or []:
        lines.append(f"  - *{t.get('name')}* -- {t.get('what')} ({t.get('count')} of {t.get('of')}, {t.get('source')})")
        for p in t.get("people") or []:
            lines.append(f"    - {p.get('name')} [{p.get('side')}, {p.get('option')}]: \"{p.get('text')}\"")
        faults = topic_faults(t)
        lines.append(f"    - judged: {'holds every rule' if not faults else '; '.join(faults)}")
    return lines


def report_markdown(out: dict) -> str:
    six = out.get("after_six") or {}
    lines = ["# Spec 182 -- the Insights topics (keel-cloud 334)", "",
             f"## After the six (read {six.get('waited_s')} s after the last answer; still grouping: "
             f"{six.get('grouping') or 'none'})", ""]
    for card in six.get("cards") or []:
        lines += _card_lines(card)
    for key, title in (("join", "The join stranger"), ("new", "The new stranger")):
        rec = out.get(key)
        if not rec:
            continue
        lines += ["", f"## {title} ({'PASS' if rec['passed'] else 'FAIL'}; response {rec['status']}, whys "
                      f"{rec['whys']}, Insights read {rec['insights_waited_s']} s after)", ""]
        lines += [f"- {'ok' if c['ok'] else 'FAIL'} -- {c['what']}: {c['served']}" for c in rec["checks"]]
        lines += ["", "Importance after:"] + _card_lines(rec["after"])
    return "\n".join(lines) + "\n"
