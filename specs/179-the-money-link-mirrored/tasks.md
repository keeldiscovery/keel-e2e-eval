# Tasks -- spec 179

Base: `origin/master` `f3b1c44` (spec 178 amendment 3 merged) + the spec at `a777398`. Built 2026-11-29 (16:40 ET
onward) by a builder (Claude Fable 5.1) in the worktree `/Users/athulrajeev/Documents/projects/wt/keel-eval-179`,
branch `spec-179`. keel-cloud read from keel-cloud-docs master `6a75dbdd` (295 + 296 merged, contract 107), keel-web
from master `f9f2edd0` (293; the 294 branch holds its spec alone at `a3e399f0`), through the worktree's sibling links.
Nothing paid: no model call, no remote walk, no stack; `make unit` only. Pushed after every commit.

- [x] T0 Set up: the worktree's `.venv` (the main checkout's, symlinked), the base's `make unit` (`git archive f3b1c44`
  into the scratchpad, the siblings linked beside it, the same venv), this file (`b5c7727`).
- [x] T1 FR-1 the sacrifice question mirrored (`43e3f92`).
- [x] T2 FR-2 the price question and the amortization mirrored (`90b69bc`).
- [x] T3 FR-3 the check clip, the window refusal, the follow-ups' band words, the judge's two rules (`1c832c4`).
- [x] T4 FR-4 the cards refreshed, the digest moved (`a0c78a5`).
- [x] T5 FR-5 the spec's tests, the moved pins, `make unit`, DRIFT #172-#176, this file.

## How each FR is met

- **FR-1 The sacrifice question** -- `harness/vectors_script.py`: `cost_question(team, occasion, job, cost, loss_clause,
  actor_plural)` is `CommercialChain.costQuestion(team, occasion, period, cost, actorPlural, lossClause)` -- the five
  frames with the final rules: hours *{Opener}, about how many extra hours{ per unit} did you | your {persona} spend
  dealing with this issue?*, hours missed *... hours of {thing}{ per unit} did you | your {persona} miss because of this
  issue?*, money *... about how much extra money{ per unit} did this issue cost you?* (both links), a count *... about
  how many {measure}{ per unit} did this issue cost you?* (both; the loss line never read), a share the standing loss
  line (`loss_line_read`: today's reading where it says no neutral verb, `NEUTRAL_READINGS`) else *... about what
  percent of {base}{ per unit} went to this issue?* / *about what percent went to this issue?*; `persona_core`,
  `unit_said`, `person_unit` / `PERSON_UNITS` (from `chain`), `YOUR_PEOPLE`, the tails, `_framed`; `per_unit` says the
  unit on both links and drops a person unit; `loss_word` lets the missed frame's *miss* through (S15);
  `stranger_cost_label` names the unit on both links (`label_unit`; the 295 follow-up carried by 296); `cost_item`
  hands the context's `actor_plural`. `founder_cost_question` (*How would you measure what this issue costs
  {actor_plural}?*, *them* with none), `COST_MODE_WORDS` and `vectors_screens.CHAIN_MODE_WORD` (*Extra money they
  spend · Extra time they spend · A share they lose*; the old words kept as `CHAIN_MODE_WORD_BEFORE_293`);
  `instructions/chain.cost_belief` says the extra and the people doing the task on every path (`extra_hours`,
  `DEALING_WITH_THIS_ISSUE`, `ON_THIS_ISSUE`); `instructions/corpus.spec295_extra` reads the recorded (revision 25)
  sentences by 295's rule. Checked, nothing paid: the sheet's 36 seeds x 2 links word for word, the founder's 23 cases,
  the 17 commercial-chain fixtures' questions and labels (`tests/test_the_money_link_mirrored_179.py`).
- **FR-2 The price question** -- `instructions/chain.py`: `stranger_price_question(name, price, cost, role_word,
  occasion, team)` is `CommercialChain.priceQuestion` (*If {name} fixed this issue, how much would you pay for it
  {period}{, per unit}?*; the share form; `stem_unit`, `served_unit`, `BUYER_UNITS`, `FEE_PERIODS`, `leaning_word`);
  `amortized(price, cost)` is `AmortizedPrice.of` (`FIXED · SHARE · SPREAD_PLAN · SPREAD_ONCE · ONE_OFF · FREE`,
  `PERIODS_A_YEAR`, two decimals HALF_UP), `fee_floor` / `fee_top` / `fee_spread` / `fee_bands` / `ladder_bands` /
  `ladder_floor` / `fee_at_or_above` / `fee_beyond` / `served_as_before` / `fee_labels`, the words `figure_said` /
  `tile` / `beside` / `founder_line` / `floor_said` / `low_or_more` / `founder_range` / `suffix` / `price_line`;
  `codes(price, cost)` the one ladder (`recorded_codes` the two a lock before 296 served and the corpus records);
  `reached(price, pick, cost)` against the floor; `one_fee_pick`. `vectors_script.founder_side` holds the price's
  edge at the fee's floor; `served_price_pick` answers a recorded two-step pick as the one fee on a lock from 296
  (applied in `corpus_scenario` beside the friction adapter); `interviewer_fake.unit_of` reads the new stems
  (`BandSaid.PAY` / `ONE_FEE`); `brief_facts.chain_price_median_for` reads the median off the fee's rungs with
  `askedAs`; `corpus.price_ladder_codes(low, price, cost)`. Checked: the page of record's 37 x 2 stems word for
  word, the figure and period per case, the bands per shape (the cloud's `OneFeeStemCorpusTest.SHAPES`), the 17
  fixtures' price stems, bands and brief lines, the `askedAs` table's eleven shapes.
- **FR-3 The link and the lock** -- `interviewer_fake.KINDS` + `CHECK` (last), `check_clip`, `check_ref`;
  `interviewer_marks._expected_kinds(..., with_check)` puts CHECK after OPENING / CONDITION and before PLATE_BEFORE /
  SOLUTION where the role serves a check (`spoken_order` reads the set for one, as for CONDITION);
  `interviewer_leg._check_place`, the role record's `check`, the framing words' `CHECK`; `three_views_strangers` waits
  for the check's clip on the check step (`row["check_clip"]`). `feedback_marks.WINDOW_MISSING` /
  `WINDOW_MISSING_REMEDY`. `fake.FORMS["problem.importance"]["shorter"]` (*Why do those two ...*), `shorter_of` the
  block's shorter on two picks alone, `said_back(code, label)` (`PurchaseFriction.saidBack`); the judge's prompt rules
  1 and 2 (`quality/readers/follow-ups-judge.md`); `follow_ups.code_reads` says the answer back on the short form and
  *those two*.
- **FR-4 The card** -- `quality/readers/dimensions.md`: Existing sacrifice's section 1 the registry's 295 meaning, its
  stranger paragraph the final frames (*extra*, *your {persona}*, the unit on both links, the standing share lines,
  the give-way, the label on both links), its good example on both links; Price's stranger paragraph the one-fee stem,
  the amortization per shape, the one ladder and one pick, the `askedAs` words, section 3 on the fee's floor, the good
  example (Fresco, Codyco); section 7 byte for byte the cloud's. `quality/cards.py`: `CARDS_SHA256` `1cd47ecb...`,
  `CARDS_MOVED_179`. The cloud's copy (295's vendoring of spec 178's file, `ae7f7b05...`) differs in the two cards and
  owes the re-vendor (DRIFT #172).
- **FR-5 Unit** -- `tests/test_the_money_link_mirrored_179.py` (109 tests: the sheet, the 23 cases, the details, the
  persona / unit / give-way, the label, the founder's question / modes / belief, the 17 fixtures, the 37 x 2 stems,
  the amortization per shape, the pick read against the floor, the band words / stem unit / chain median, contract 107,
  the check clip, the follow-ups' two rules, the cards); the moved pins below; `make unit` below.

## The lines moved (old -> new), by pin

- `tests/test_lock_frontier_110.py` `FRAMES`: quote *... deals per sales team did you not keep?* -> *... deals per sales
  team did this issue cost you?*; search *... did you give up on because search showed only sellers' pages?* -> *...
  questions did this issue cost you?*; reading session *... school days did the child read with no one listening?* ->
  *... days did this issue cost you?*; daily log *... hours per site did your team spend on the daily log?* -> *...
  extra hours per site did your people spend dealing with this issue?*; group conversation *in about how many
  conversations did you not get the thread?* -> *... conversations did this issue cost you?*; billing cycle *... were
  what billing staff or a billing company costs?* -> *... went to this issue?*; shipment *... did you see go?* -> *...
  went to this issue?*; the four standing share lines unchanged. `test_with_no_loss_line...`: the frames.
  `test_the_mirror_is_keel_clouds_seventeen_worked_cases`: the persona handed (the actor pluralised).
- `tests/test_cloud_238_241_mirror_148.py`: recipes *did you not keep track of?* -> *did this issue cost you?* (and
  *per household* now said on the own link); nights *did you not get?* -> *did this issue cost you?*; callbacks per
  office the same; deals with the clause *went to a faster competitor?* -> *did this issue cost you?*; the standing
  share lines and the Check note unchanged.
- `tests/test_cloud_219_228_mirror_141.py` `LOSS_ITEMS`: 13-aircaps *did you not keep the thread of?* / *did you stop
  following the thread of?* -> *did this issue cost you?* (both: a count reads no clause); 08-fresco *hours per site did
  your team spend on the daily log?* -> *extra hours per site did your people spend dealing with this issue?*.
- `tests/test_cloud_216_mirror_139.py` the belief: *US general contractors already spend about $800 to $1,000 ...* ->
  *Construction superintendents already spend an extra $800 to $1,000 ...*; *Hotel groups already lose about 5% ...*
  -> *Reservation agents already lose ...*; hours *30 to 60 hours* -> *30 to 60 extra hours*.
- `tests/test_screens_as_drawn_090.py`: the modes to 293's words.
- `tests/test_the_follow_ups_judged_177.py`: the two-pick line past the cap *Why does getting sign-off from busy
  signers matter more ...* -> *Why do those two matter more to you than running an approved payroll without errors?*;
  `shorter_of` the block's shorter; the cloud's cards sha pin (`a679faf0` -> `ae7f7b05` or the re-vendor).
- `tests/test_dimension_cards_131.py` `EXAMPLES`: Existing sacrifice's good stem -> the decision-maker's final line;
  Price's good stem -> *If Fresco fixed this issue, how much would you pay for it a month, per site?*.

## Judgement calls

1. **The JSON's bands on a fixed fee are not the cloud's.** `price-backtest.json`'s `bands_one` draws a fixed fee's
   bands as the ladder's own points; keel-cloud 296 keeps spec 115's ladder (the low an edge) on a fixed fee and a
   share and uses the ladder's own points on a spread figure alone (`OneFeeStemCorpusTest.SHAPES`, the record's
   table). The eval mirrors the cloud's code; the JSON's stems (the lines the spec names) match word for word.
2. **A price before the chain** (no `shape`): spec 073's ladder and the founder's band's floor as today (`PriceLadder`
   in the cloud; `corpus.price_ladder_codes` / `price_floor` here) -- `fee_bands` / `fee_floor` branch on
   `before_the_chain`.
3. **The corpus's two-step picks.** Revision 25 records 13-aircaps' and 21-codyco's people on the two ladders; 296 moved
   no revision. Rule C keeps validating the record against `recorded_codes`; the wire's one ladder is `codes(price,
   cost)`; the walk answers a two-step pick as the one fee it implies (`one_fee_pick`: the one-off band's floor over
   the plan's periods plus the plan band's floor, placed on the one ladder; a refusal on either step would-not-pay) --
   the eval's reading of the cloud's judgement call 10 (which re-read the fixtures' mock amounts); each re-expression a
   finding. The next corpus revision should record one-fee picks.
4. **The fee's would-not-pay label by link**: *I wouldn't pay a fee* on the person's own link of a share (keel-cloud 129
   FR-5), *I wouldn't pay for this* on the decision-maker's (`fee_labels(fee, currency, team)`); the 17 fixtures agree.
5. **The persona on the 17 fixtures**: their `actor_plural` is null; the cloud derives it from the actor; the eval's
   `chain.plural_words` stands in for the test. The questions and labels match on all 17; the beliefs on 7 (the other
   10 differ by the fixture's qualifier words, not by 295's rule) -- the beliefs are pinned on the cloud's own examples
   instead.
6. **The cards' section 7 stays byte for byte the cloud's** (177's rule); 296's note on the follow-up's `{band}` sits
   at the end of the Price card's stranger paragraph instead.
7. **`shorter_of` on one pick is None**: `FollowUpComposer.wording` reads Importance's shorter only past the cap on
   two picks; a one-pick line past the cap falls to the fallback as before.
8. **The check clip on the strangers' walk**: the money link's check step waits for `clips.check` as the condition
   step waits for `clips.condition` (`il.wait_condition_clip`, the same timeline read); a lock from before 295 (no
   ref) waits for nothing. The AI-interviewer leg (`interviewer_leg._Walk`) walks no money link, so it records the
   check's place and words alone.
9. **`WINDOW_MISSING` is pinned, never met**: the walker always chooses a window (`window_then_ready`), so no walk
   leg provokes the refusal; the code, the remedy and the enum's last value are mirrored and pinned on the openapi
   and `Project.java`.
10. **`MONEY_POINTS` aligned** with keel-cloud 122 FR-4's six points above a million (an old gap, found while mirroring
    `ladderBands`); no founder low under 250,000 moves a rung.
11. **`checkNote` unchanged** (keel-cloud 295 judgement call 4): the as-typed note still fires where the served share
    line is the founder's line said to the person (GAVE_UP in 148's test); the cloud says the same.
12. **The spoken tests' order dependence**: `tests/test_instruction_spoken.py`'s four and
    `test_lock_frontier_110::test_a_record_written_after_170_keeps_every_rule` are red when those files run alone on
    the base tree too, green in the full run on both trees (a fixture another file primes) -- read by name against the
    full base run, never by a partial run.
13. **Commit attribution**: the brief's (Claude Fable 5.1), which is this session's model.

## make unit

The main checkout's `.venv` (symlinked); the siblings the main checkouts (keel-cloud-docs `6a75dbdd`, keel-web
`f9f2edd0`).

- **Base** (`f3b1c44`'s tree, 16:41-16:49 ET, 530 s): **126 failed, 6294 passed, 200 skipped** (spec 177's final was
  125 / 6303 / 192 on its siblings; the siblings moved under it -- keel-cloud 295 / 296, keel-web 293 -- which is the
  re-measure the brief asks for).
- **Final** (this tree at `efd8922`, 17:32-17:40 ET, 445 s): **126 failed, 6411 passed, 192 skipped**.

Against the base, by name (`comm` over the FAILED / ERROR lines):

- **New reds of this spec's: none.** Six names are red in the final run and not in the base's list, and none is this
  spec's: `test_instruction_spoken.py`'s four (`..._marks_those_alone`, `..._ability_four...`,
  `..._keeps_every_rule_and_nothing_is_known_apart`, `..._follows_registry_revision_13s_five_changes`),
  `test_lock_frontier_110::test_a_record_written_after_170_keeps_every_rule` and
  `test_haiku_5_5_121::test_the_request_matches_keel_clouds_own_record_where_the_checkout_has_it` -- each reads a
  build output in the keel-cloud-docs checkout (`build/haiku-5-5-requests.txt` is dated 16:45:42 ET, written by a
  gradle run in that checkout while the base run was going; the spoken record and brief facts beside it), so the base
  run skipped them (200 skipped) and the final run meets them (192 skipped); run now on the base tree
  (`git archive f3b1c44`, the same siblings) the same six are red the same way (17:33 ET). Owed to those files' own
  pins against the sibling's record, not to this spec.
- **Base reds turned green: six**, by name --
  `test_dimension_cards_131::test_the_card_says_its_rows_meaning_word_for_word[commercial.existing_sacrifice]` (the
  card's meaning the registry's 295 words), `test_interviewer_marks::test_the_kinds_are_keel_clouds_own` and
  `test_the_strangers_conversation_174::test_the_kinds_and_the_player_lines_are_cloud_287s` (CHECK in the enum),
  `test_lock_frontier_110::test_the_mirror_is_keel_clouds_seventeen_worked_cases` (the 17 fixtures' questions and
  labels on 295's frames and 296's labels), `test_the_follow_ups_judged_177::test_the_fallbacks_forms_second_stem_and_headings_are_the_registrys`
  (Importance's `shorter`) and `::test_section_seven_is_on_the_nine_rungs_cards_byte_for_byte_the_clouds` (the
  cloud's cards sha pin moved).
- **+117 passed**: the spec's 109, the six greens, and the moved pins' re-runs.
- **The other 120 reds are the base's** (the same names), owed elsewhere: keel-web 284-293's selectors and words (154,
  `test_interviewer_screens`, 157, 159, 075, 076, 092, 130, 172, the ladder test's keel-web pins), keel-cloud
  289-296's contracts on the 13x / 14x mirrors and their old cards digests (`test_the_reader_digest_is_*`), 161's
  `== CONTRACT` pin, 088, 089, 110's registry-codes pin, 121, 087, 133's Commitment example, `test_report_marks`'
  headings.

## What keel-cloud 295 / 296 and keel-web 293 / 294 did that the spec did not foresee

- The page of record's JSON draws a fixed fee's bands as the ladder's points; the cloud keeps spec 115's (judgement call 1).
- A share's would-not-pay rung reads *I wouldn't pay a fee* on the own link alone (keel-cloud 129 FR-5, kept by 296).
- keel-cloud 295 FR-6 re-vendored spec 178's cards whole, so the cloud's copy now lags this spec's two cards (DRIFT #172).
- keel-web 294 is a spec-only branch (`a3e399f0`): the `askedAs` line, the Check's row, the one price item and the
  tile's standard are not drawn yet; the eval mirrors the wire alone (DRIFT #176 d).
- The corpus's `actor_plural` is null on the chain fixtures; the cloud derives the persona from the actor (judgement
  call 5).
- The 296 follow-up carried the 295 label change (the unit on a consumer link's value box) -- mirrored in FR-1.

## Commits

| Commit | Task | What |
|---|---|---|
| `b5c7727` | T0 | the worktree, the venv, the base's make unit, this file |
| `43e3f92` | T1 | FR-1 the sacrifice question's final frames, the label, the founder's question, the modes, the belief, `spec295_extra` |
| `90b69bc` | T2 | FR-2 the one-fee stem, the amortization, the floor, the askedAs words, the brief's line, the one-fee pick, `unit_of`, the chain median |
| `1c832c4` | T3 | FR-3 the CHECK clip, WINDOW_MISSING, *those two*, `said_back`, the judge's two rules |
| `a0c78a5` | T4 | FR-4 the two cards refreshed, the digest moved, the example pins |
| `7906fa7` | T5 | the spec's tests, the moved pins, DRIFT #172-#176, this file |
| `efd8922` | T5 | the 123 belief pins moved |
| (this commit) | T5 | the final `make unit` line, this file |

## Open

- The cloud's re-vendor of the two money cards (DRIFT #172) and `RespondentReview.CARDS_SHA256`.
- The next corpus revision recording the one-fee picks on 13-aircaps and 21-codyco (judgement call 3).
- keel-web 294 as it lands: the walker's read of the `askedAs` line, the Check's Price row and the tile's standard.
- The judge's re-run (one paid call, on the founder's word) with the two rules as decided.
