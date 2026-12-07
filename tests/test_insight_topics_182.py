"""Spec 182 amendment (keel-cloud 334): the Insights topics' judging rules and the join / new judgement, without a stack."""

from __future__ import annotations

from evals import insight_topics as itp
from evals import told_scenarios as tsc

SAID = "Getting the shippers to put the right size on the paperwork the first time, so I'm not chasing corrections."


def topic(name="Wrong sizes on the paperwork", what="Shippers put the wrong size on the paperwork, so corrections "
          "get chased.", count=1, people=None, source="WORDS"):
    return {"name": name, "what": what, "count": count, "of": 5, "source": source,
            "people": people if people is not None else [{"name": "Angela", "text": SAID, "option": "None of these",
                                                          "side": "AGAINST"}]}


def test_a_plain_topic_holds_every_rule():
    assert itp.topic_faults(topic()) == []


def test_the_name_is_a_short_noun_phrase_without_a_number():
    assert itp.topic_faults(topic(name="Shippers write the wrong size on the paperwork every single time again"))
    assert itp.topic_faults(topic(name="Ten wrong sizes 10"))
    assert itp.topic_faults(topic(name="The paperwork is wrong."))


def test_what_is_one_sentence_without_advice_or_new_numbers():
    assert itp.topic_faults(topic(what="Shippers put the wrong size on the paperwork. Corrections get chased."))
    assert itp.topic_faults(topic(what="Shippers put the wrong size on the paperwork, so you should check it."))
    assert itp.topic_faults(topic(what="Shippers put the wrong size on 30 percent of the paperwork."))
    assert itp.topic_faults(topic(what="Shippers put the wrong size on the paperwork?"))
    assert any("shares no word" in f for f in itp.topic_faults(topic(what="Trucks arrive late at night.")))


def test_traceable_and_only_the_people_against():
    assert itp.topic_faults(topic(people=[]))
    supporter = [{"name": "Rosa", "text": SAID, "option": "x", "side": "FOR"}]
    assert any("not counted against" in f for f in itp.topic_faults(topic(people=supporter)))


def test_an_answers_group_has_no_sentence_to_judge():
    assert itp.topic_faults(topic(name="Below your low", what=None, source="ANSWERS",
                                  people=[{"name": "A", "text": None, "option": "x", "side": "AGAINST"}])) == []


def test_cards_and_grouping_read_the_wire():
    standings = {"insights": [{"dimension": "problem.importance", "status": "HOLDING", "state": "GROUPED",
                               "notWorking": [topic()]},
                              {"dimension": "problem.frequency", "status": "HOLDING", "state": "GROUPING",
                               "notWorking": []}]}
    assert itp.grouping(standings) == ["problem.frequency"]
    assert itp.importance(standings)["topics"][0]["name"] == "Wrong sizes on the paperwork"


def _card(*topics):
    return {"dimension": tsc.PROBLEM_IMPORTANCE, "topics": list(topics)}


def test_join_needs_the_same_name_and_sentence_count_plus_one_and_nothing_added():
    quote = itp.JOIN.whys[tsc.PROBLEM_IMPORTANCE]
    joined = topic(count=2, people=topic()["people"] + [{"name": "Luis", "text": quote, "side": "AGAINST"}])
    assert itp.judge_join(_card(topic()), _card(joined), quote).passed
    renamed = dict(joined, name="Bad sizes from shippers")
    assert not itp.judge_join(_card(topic()), _card(renamed), quote).passed
    own = topic(name="Real size on the bill", what="Shippers do not write the real size on the bill of lading.",
                people=[{"name": "Luis", "text": quote, "side": "AGAINST"}])
    assert not itp.judge_join(_card(topic()), _card(topic(), own), quote).passed


def test_new_needs_a_new_topic_of_one_and_every_old_one_unchanged():
    quote = itp.NEW.whys[tsc.PROBLEM_IMPORTANCE]
    new = topic(name="Empty trailers not at the doors", what="The yard driver does not spot the empty trailers at "
                "the right doors.", people=[{"name": "Priya", "text": quote, "side": "AGAINST"}])
    assert itp.judge_new(_card(topic()), _card(topic(), new), quote).passed
    rewritten = dict(topic(), what="Shippers write wrong sizes.")
    assert not itp.judge_new(_card(topic()), _card(rewritten, new), quote).passed
    placed = topic(count=2, people=topic()["people"] + [{"name": "Priya", "text": quote, "side": "AGAINST"}])
    assert not itp.judge_new(_card(topic()), _card(placed), quote).passed


def test_the_two_extra_strangers_are_anchored_and_answer_none_of_these():
    for s in (itp.JOIN, itp.NEW):
        assert s.importance == "none" and tsc.PROBLEM_IMPORTANCE in s.whys
        assert any(d in s.story.lower() for d in ("tuesday", "thursday"))


def test_the_report_quotes_every_topic_verbatim():
    out = {"after_six": {"waited_s": 12, "grouping": [], "cards": [_card(topic())]}}
    text = itp.report_markdown(out)
    assert "*Wrong sizes on the paperwork*" in text and SAID in text and "holds every rule" in text


def test_placed_waits_for_the_strangers_words_in_a_topic():
    quote = itp.NEW.whys[tsc.PROBLEM_IMPORTANCE]
    before = {"insights": [{"dimension": tsc.PROBLEM_IMPORTANCE, "state": "GROUPED", "notWorking": [topic()]}]}
    assert not itp.placed(before, tsc.PROBLEM_IMPORTANCE, quote)
    new = topic(name="Empty trailers", people=[{"name": "Priya", "text": quote, "side": "AGAINST"}])
    after = {"insights": [{"dimension": tsc.PROBLEM_IMPORTANCE, "state": "GROUPED", "notWorking": [topic(), new]}]}
    assert itp.placed(after, tsc.PROBLEM_IMPORTANCE, quote)
    assert itp.placed({"insights": [{"dimension": tsc.PROBLEM_IMPORTANCE, "state": "RAW"}]}, tsc.PROBLEM_IMPORTANCE, quote)
