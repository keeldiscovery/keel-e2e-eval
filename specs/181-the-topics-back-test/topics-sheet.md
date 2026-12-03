# The topics back-test -- spec 181 (keel-cloud 307 / 308), 20261203T010448Z

keel-cloud `b5303e29` at `/Users/athulrajeev/Documents/projects/wt/keel-cloud-308` (contract 114, `canon/openapi-v2.yaml` sha256 `6c3cf1b27b8b274a3335ed8b5a3ffb55b6ebe0eff62ac1df5b571d4f0148edac`), keel-e2e-eval `cba63b7`; 10 cases, legs atoms, topics, match, N=3 on `claude-sonnet-5-5` at `medium` through the Messages API in the executor's shape (StructuredOutput offered, tool_choice unset, adaptive thinking, 120 s); 286 s; bundle `/Users/athulrajeev/Documents/projects/wt/keel-eval-181/runs/20261203T010448Z-topics`.

The instructions as read (sha256, first 16): `story-turn.md` `139b236302d6f541`, `story-topics.md` `d98082e1f01818ac`, `experience-read.md` `9b177fb2764a1ce0`, `experience-code.md` `6dce8a358b871fb9`, `topic-candidates.md` `f15258458540bd4b`.

Corrections to the fixtures' expectations before this run: none.

## Verdict

- **FAIL** -- every break below names the case, the leg and the rule
- cost: 2869203 in / 128713 out over 408 calls, about $7.03 at list

### atoms -- FAIL

- rung: n=39 calls, p50=4.1 s, p90=4.7 s, max=5.2 s, prose=0, errors=0, repair turns=9, $0.88
- held -- every case read (no refusal, no call lost): 0 breaks
- **BROKEN** -- no row holds a cost: 3 rows holding a cost of 135
  - FAIL 09-karsa r1: row 'On Binance every dollar costs a few percent over the real rate' holds the cost atom 'Every dollar on Binance costs a few percent over the real rate'
  - FAIL 09-karsa r2: row 'On Binance every dollar costs a few percent over the real rate' holds the cost atom 'Every dollar on Binance costs a few percent over the real rate'
  - FAIL 09-karsa r3: row 'On Binance every dollar costs a few percent over the real rate' holds the cost atom 'Every dollar on Binance costs a few percent over the real rate'
- **BROKEN** -- no row fails clauseFaults after the repair: 4 clause faults
  - FAIL 09-karsa r1: limits row 1 ("The exchange companies ration the dollars, you go in for eight hundred and they'll sell you two hundred") joins two clauses with "and": one limitation is one clause -- write each shortfall as its own row, and a wait, a delay or what it costs them as a cost, never a row; a restatement keeps the first wording
  - FAIL 09-karsa r2: limits row 2 ("You go in for eight hundred and they'll sell you two hundred") joins two clauses with "and": one limitation is one clause -- write each shortfall as its own row, and a wait, a delay or what it costs them as a cost, never a row; a restatement keeps the first wording
  - FAIL 09-karsa r3: limits row 1 ("The exchange companies ration the dollars, you go in for eight hundred and they'll sell you two hundred") joins two clauses with "and": one limitation is one clause -- write each shortfall as its own row, and a wait, a delay or what it costs them as a cost, never a row; a restatement keeps the first wording
  - FAIL 15-voltair r2: limits row 3 ("The top is where it fails and that's the part you can't see") joins two clauses with "and": one limitation is one clause -- write each shortfall as its own row, and a wait, a delay or what it costs them as a cost, never a row; a restatement keeps the first wording
- **BROKEN** -- the count of rows equals rows_expected's limits in at least 9 of 10 cases a run: r1 5/10, r2 2/10, r3 5/10
  - FAIL 12-transload r1: 5 rows, 4 expected
  - FAIL 14-code-four r1: 3 rows, 4 expected
  - FAIL 16-pairio r1: 5 rows, 4 expected
  - FAIL 18-careforce r1: 5 rows, 4 expected
  - FAIL 19-veles r1: 6 rows, 5 expected
  - FAIL 09-karsa r2: 5 rows, 4 expected
  - FAIL 12-transload r2: 5 rows, 4 expected
  - FAIL 15-voltair r2: 5 rows, 4 expected
  - FAIL 16-pairio r2: 5 rows, 4 expected
  - FAIL 18-careforce r2: 6 rows, 4 expected
  - FAIL 19-veles r2: 6 rows, 5 expected
  - FAIL 20-lemma r2: 5 rows, 4 expected
  - FAIL payroll r2: 3 rows, 2 expected
  - FAIL 12-transload r3: 5 rows, 4 expected
  - FAIL 16-pairio r3: 5 rows, 4 expected
  - FAIL 18-careforce r3: 6 rows, 4 expected
  - FAIL 19-veles r3: 6 rows, 5 expected
  - FAIL 20-lemma r3: 5 rows, 4 expected
- **BROKEN** -- the same split across the runs in at least 9 of 10 cases: 3/10
  - FAIL 09-karsa: r1 [[-1], [0], [1], [2]] / r2 [[-1], [0], [0], [1], [2]] / r3 [[-1], [0], [1], [2]]
  - FAIL 14-code-four: r1 [[0], [1], [2]] / r2 [[-1], [0], [1], [2]] / r3 [[-1], [0], [1], [2]]
  - FAIL 15-voltair: r1 [[0], [1], [2], [3]] / r2 [[0], [1], [1], [2], [3]] / r3 [[0], [1], [2], [3]]
  - FAIL 16-pairio: r1 [[0], [0], [1], [2], [2, 3]] / r2 [[0], [0], [1], [2], [3]] / r3 [[0], [0], [1], [2], [3]]
  - FAIL 18-careforce: r1 [[0], [0], [1], [2], [3]] / r2 [[-1], [0], [0], [1], [2], [3]] / r3 [[-1], [0], [0], [1], [2], [3]]
  - FAIL 20-lemma: r1 [[0], [0], [1], [2]] / r2 [[0], [0], [1], [2], [3]] / r3 [[-1], [0], [0], [1], [2]]
  - FAIL payroll: r1 [[0], [1]] / r2 [[0], [0], [1]] / r3 [[0], [1]]
- held -- prose 0 and p90 <= 6 s: prose 0, p90 4.7 s

### topics -- FAIL

- rung: n=39 calls, p50=3.7 s, p90=6.0 s, max=8.3 s, prose=0, errors=0, repair turns=9, $0.47
- **BROKEN** -- StoryTopics.check clean without the fallback in every run: 2 fallbacks of 30
  - FAIL 14-code-four r3: fell back (TP6: topics[0].definition is 23 words; one sentence of at most 20)
  - FAIL 16-pairio r2: fell back (TP6: topics[0].definition is 21 words; one sentence of at most 20)
- **BROKEN** -- the grouping equals topics_expected in at least 9 of 10 cases a run: r1 4/10, r2 4/10, r3 4/10
  - FAIL 11-issen r1: [[0], [1], [2], [3]], expected [[0], [1], [2, 3]]
  - FAIL 12-transload r1: [[0, 3], [1], [2]], expected [[0], [1], [2, 3]]
  - FAIL 14-code-four r1: [[0], [1], [2], [3]], expected [[0, 3], [1, 2]]
  - FAIL 15-voltair r1: [[0], [1], [2], [3]], expected [[0], [1], [2, 3]]
  - FAIL 18-careforce r1: [[0, 3], [1], [2]], expected [[0], [1, 2], [3]]
  - FAIL 20-lemma r1: [[0], [1], [2], [3]], expected [[0], [1], [2, 3]]
  - FAIL 11-issen r2: [[0], [1], [2], [3]], expected [[0], [1], [2, 3]]
  - FAIL 14-code-four r2: [[0], [1], [2], [3]], expected [[0, 3], [1, 2]]
  - FAIL 15-voltair r2: [[0], [1], [2], [3]], expected [[0], [1], [2, 3]]
  - FAIL 16-pairio r2: [[0], [1], [2], [3]], expected [[0], [1], [2, 3]]
  - FAIL 18-careforce r2: [[0, 3], [1], [2]], expected [[0], [1, 2], [3]]
  - FAIL 20-lemma r2: [[0], [1], [2], [3]], expected [[0], [1], [2, 3]]
  - FAIL 11-issen r3: [[0], [1], [2], [3]], expected [[0], [1], [2, 3]]
  - FAIL 12-transload r3: [[0, 3], [1], [2]], expected [[0], [1], [2, 3]]
  - FAIL 14-code-four r3: [[0], [1], [2], [3]], expected [[0, 3], [1, 2]]
  - FAIL 15-voltair r3: [[0], [1], [2], [3]], expected [[0], [1], [2, 3]]
  - FAIL 18-careforce r3: [[0, 3], [1, 2]], expected [[0], [1, 2], [3]]
  - FAIL 20-lemma r3: [[0], [1], [2], [3]], expected [[0], [1], [2, 3]]
- **BROKEN** -- the same grouping across the runs in at least 9 of 10 cases: 7/10
  - FAIL 12-transload: r1 [[[0, 3], [1], [2]], []] / r2 [[[0], [1], [2, 3]], []] / r3 [[[0, 3], [1], [2]], []]
  - FAIL 16-pairio: r1 [[[0], [1], [2, 3]], []] / r2 [[[0], [1], [2], [3]], []] / r3 [[[0], [1], [2, 3]], []]
  - FAIL 18-careforce: r1 [[[0, 3], [1], [2]], []] / r2 [[[0, 3], [1], [2]], []] / r3 [[[0, 3], [1, 2]], []]
- **BROKEN** -- the persona's language: at least 9 of 10 headings a run carry a trade word of the case and none of another's: r1 28/34, r2 29/35, r3 25/33
  - FAIL 11-issen r1: 'No answering aloud at speed' holds no trade word of the case
  - FAIL 14-code-four r1: 'Same facts typed three times' holds no trade word of the case
  - FAIL 14-code-four r1: 'Reports written next day from memory' holds no trade word of the case
  - FAIL 16-pairio r1: 'Fix depends on who is on shift' holds no trade word of the case
  - FAIL 16-pairio r1: 'Fixes never written down' holds no trade word of the case
  - FAIL 18-careforce r1: 'No time set aside for calls' holds no trade word of the case
  - FAIL 11-issen r2: 'Never answering back at speed' holds no trade word of the case
  - FAIL 14-code-four r2: 'Same facts typed three times' holds no trade word of the case
  - FAIL 14-code-four r2: 'Reports written next day from memory' holds no trade word of the case
  - FAIL 16-pairio r2: 'How fast it gets fixed depends' holds no trade word of the case
  - FAIL 16-pairio r2: 'The answer is buried in four' holds no trade word of the case
  - FAIL 20-lemma r2: 'Failing examples gathered by hand' holds no trade word of the case
  - FAIL 09-karsa r3: 'Nobody holds the money in the middle' holds no trade word of the case
  - FAIL 11-issen r3: 'No answering back at speed' holds no trade word of the case
  - FAIL 14-code-four r3: 'The officer has to sit and' holds no trade word of the case
  - FAIL 14-code-four r3: 'The reports from the end of' holds no trade word of the case
  - FAIL 16-pairio r3: 'Fix depends on who is on shift' holds no trade word of the case
  - FAIL 16-pairio r3: 'Fixes never written down' holds no trade word of the case
  - FAIL 20-lemma r3: 'Failing examples gathered by hand' holds no trade word of the case
  - FAIL 20-lemma r3: 'No record of what worked' holds no trade word of the case
- **BROKEN** -- every excerpt passes the spoken-form guard: 8 excerpts refused of 102
  - FAIL 14-code-four r3: 'The officer has to sit and watch the whole video back to type it' -- not one sentence
  - FAIL 14-code-four r3: 'The forms want the same facts typed again in three places because none of the tools talk to each other' -- not one sentence
  - FAIL 14-code-four r3: 'Finding the right clip means logging into one system for the camera and another for the evidence' -- not one sentence
  - FAIL 14-code-four r3: 'The reports from the end of the night get written the next day from memory' -- not one sentence
  - FAIL 16-pairio r2: 'How fast it gets fixed depends on whether the one person who has seen it before is on shift' -- not one sentence
  - FAIL 16-pairio r2: 'The answer is buried in four hundred pages of OEM manual written for the people who built the machine' -- not one sentence
  - FAIL 16-pairio r2: 'Nobody writes down what the fault actually was' -- not one sentence
  - FAIL 16-pairio r2: 'The next tech who gets that machine has no history of it to look at' -- not one sentence
- held -- prose 0 and p90 <= 6 s: prose 0, p90 6.0 s

### match -- PASS

- rung: n=330 calls, p50=2.5 s, p90=3.5 s, max=6.4 s, prose=0, errors=0, repair turns=88, $5.68; first-and-second coding agreement 110/112 atoms (no bar: the baseline), third codings 2 (timings reported only on this leg)
- held -- every phrasing read (no call lost): 0 breaks
- held -- the coded topic equals the expected one for at least 9 of 10 phrasings a run: r1 42/45, r2 44/45, r3 44/45
  - 11-issen s1 r1 (other-words): expected 2, coded [], own ["didn't say a single word out loud"] -- "So I did my lesson on the app, kept the streak going, and didn't say …"
  - 12-transload s3 r1 (other-mechanism): expected none, coded [1], own ['frame kept misreading the big crated stuff'] -- "The frame kept misreading the big crated stuff, reading the pallet tw…"
  - 12-transload s3 r2 (other-mechanism): expected none, coded [1], own ['frame kept misreading the big crated stuff'] -- "The frame kept misreading the big crated stuff, reading the pallet tw…"
  - 12-transload s3 r3 (other-mechanism): expected none, coded [1], own ['frame kept misreading the big crated stuff'] -- "The frame kept misreading the big crated stuff, reading the pallet tw…"
  - 20-lemma s1 r1 (other-words): expected 2, coded [], own ['it started refusing a bunch of normal refunds'] -- "I changed two lines in the system prompt, shipped it, and then it sta…"
- held -- the same answer across the runs for at least 9 of 10 phrasings: 43/45
  - 11-issen s1: r1 [] / r2 [2] / r3 [2]
  - 20-lemma s1: r1 [] / r2 [2] / r3 [2]
- held -- never a cost phrasing counted on a topic: 0 cost phrasings on a topic of 30
- held -- the same consequence of another mechanism lands on none in at least 8 of 10 a run: r1 9/10, r2 9/10, r3 9/10
  - 12-transload s3 r1 (other-mechanism): expected none, coded [1], own ['frame kept misreading the big crated stuff'] -- "The frame kept misreading the big crated stuff, reading the pallet tw…"
  - 12-transload s3 r2 (other-mechanism): expected none, coded [1], own ['frame kept misreading the big crated stuff'] -- "The frame kept misreading the big crated stuff, reading the pallet tw…"
  - 12-transload s3 r3 (other-mechanism): expected none, coded [1], own ['frame kept misreading the big crated stuff'] -- "The frame kept misreading the big crated stuff, reading the pallet tw…"
- held -- unsure at most 1 in 10 phrasings a run: r1 0/45, r2 0/45, r3 0/45

## atoms -- every case, every run

The rows read after the repair turn, each with the atoms of `rows_expected` it holds (`?` / `-1` none, two = fused) and any cost it holds; the costs heard; the clause faults (code's, after the repair).

| case | run | s | rows / want | repaired | rows read (atoms) | costs heard | faults |
|---|---|---|---|---|---|---|---|
| `09-karsa` | 1 | 4.58+4.5 | 4 / 4 | yes | The exchange companies ration the dollars, you go in for eight hundred and they… [0]; The banks won't open a foreign currency account for a normal salaried person [1]; On Binance every dollar costs a few percent over the real rate ? COST the cost atom 'Every dollar on Binance costs a few percent over the real rate'; You're trusting a stranger with the money because there's nobody in the middle … [2] | The rest of the money stays in rupees for another month and loses value while they wait | limits row 1 ("The exchange companies ration the dollars, y… |
| `09-karsa` | 2 | 5.18+4.13 | 5 / 4 | yes | The exchange companies ration the dollars [0]; You go in for eight hundred and they'll sell you two hundred [0]; The banks won't open a foreign currency account for a normal salaried person [1]; On Binance every dollar costs a few percent over the real rate ? COST the cost atom 'Every dollar on Binance costs a few percent over the real rate'; You're trusting a stranger with the money because there's nobody in the middle … [2] | The rest of the money stays in rupees for another month and loses value while they wait | limits row 2 ("You go in for eight hundred and they'll sell… |
| `09-karsa` | 3 | 4.79+3.77 | 4 / 4 | yes | The exchange companies ration the dollars, you go in for eight hundred and they… [0]; The banks won't open a foreign currency account for a normal salaried person [1]; On Binance every dollar costs a few percent over the real rate ? COST the cost atom 'Every dollar on Binance costs a few percent over the real rate'; You're trusting a stranger with the money because there's nobody in the middle … [2] | The rest of the money stays in rupees for another month and loses value while they wait | limits row 1 ("The exchange companies ration the dollars, y… |
| `11-issen` | 1 | 3.77 | 4 / 4 |  | A tutor is hard to schedule because you're matching your one free evening with … [0]; It usually takes a few tries to find a tutor you actually click with [1]; The apps reward the streak, not the conversation [2]; The apps never make you answer back out loud at real speed [3] | Every bad tutor costs you an hour and twenty dollars |  |
| `11-issen` | 2 | 4.28 | 4 / 4 |  | A tutor is hard to schedule because you're matching your one free evening with … [0]; It usually takes a few tries to find a tutor you actually click with [1]; The apps reward the streak, not the conversation [2]; The apps never make you answer back out loud at real speed [3] | Every bad tutor costs you an hour and twenty dollars |  |
| `11-issen` | 3 | 3.13 | 4 / 4 |  | A tutor is hard to schedule because you're matching your one free evening with … [0]; It usually takes a few tries to find a tutor you actually click with [1]; The apps reward the streak, not the conversation [2]; The apps never make you answer back out loud at real speed [3] | Every bad tutor costs you an hour and twenty dollars |  |
| `12-transload` | 1 | 4.55 | 5 / 4 |  | Only a sample gets measured, maybe one pallet in ten on a good night [0]; The billing goes off the size the shipper writes on the bill of lading, rounded… [1]; Getting a pallet to the station means a forklift hauling it all the way across … [2]; On a busy night the crew just stops sending freight to the station at all [3]; Most of what crosses the dock never sees the frame [0] | The doors back up while the forklift is gone |  |
| `12-transload` | 2 | 3.78 | 5 / 4 |  | Only a sample gets measured, maybe one pallet in ten on a good night [0]; The billing goes off the size the shipper writes on the bill of lading, rounded… [1]; Getting a pallet to the station means a forklift hauling it all the way across … [2]; On a busy night the crew just stops sending freight to the station at all [3]; Most of what crosses the dock never sees the frame [0] | The doors back up while the forklift is gone |  |
| `12-transload` | 3 | 4.58 | 5 / 4 |  | Only a sample gets measured, maybe one pallet in ten on a good night [0]; The billing goes off the size the shipper writes on the bill of lading, rounded… [1]; Getting a pallet to the station means a forklift hauling it all the way across … [2]; On a busy night the crew just stops sending freight to the station at all [3]; Most of what crosses the dock never sees the frame [0] | The doors back up while the forklift is gone |  |
| `14-code-four` | 1 | 4.19 | 3 / 4 |  | The officer has to sit and watch the whole video back to type it [0]; The forms want the same facts typed again in three places because none of the t… [1]; Finding the right clip means logging into one system for the camera and another… [2] | Watching it back takes longer than the call did; The reports from the end of the night get written the next day from me… |  |
| `14-code-four` | 2 | 3.85 | 4 / 4 |  | The officer has to sit and watch the whole video back to type it [0]; The forms want the same facts typed again in three places [1]; Finding the right clip means logging into one system for the camera and another… [2]; None of the tools talk to each other ? | Watching back takes longer than the call did; The reports from the end of the night get written the next day from memor… |  |
| `14-code-four` | 3 | 4.88 | 4 / 4 |  | The officer has to sit and watch the whole video back to type it [0]; The forms want the same facts typed again in three places [1]; Finding the right clip means logging into one system for the camera and another… [2]; None of the tools talk to each other ? | Typing up the report takes longer than the call did; Every fact gets keyed in over and over; The watching back eats the… |  |
| `15-voltair` | 1 | 3.36+4.59 | 4 / 4 | yes | A lineman can only get through fifty to a hundred and fifty poles a day out of … [0]; From the ground with binoculars you can't see the top of the pole properly, the… [1]; The crew gets pulled off the patrol for storm work and trouble calls [2]; Nobody knows which poles on the circuit actually got checked [3] | The circuit takes months longer than it should |  |
| `15-voltair` | 2 | 3.65+4.58 | 5 / 4 | yes | A lineman can only get through fifty to a hundred and fifty poles a day out of … [0]; From the ground with binoculars you can't see the top of the pole properly, the… [1]; The top is where it fails and that's the part you can't see [1]; The crew gets pulled off the patrol for storm work and trouble calls [2]; Nobody knows which poles on the circuit actually got checked [3] | The circuit takes months longer than it should | limits row 3 ("The top is where it fails and that's the par… |
| `15-voltair` | 3 | 4.7 | 4 / 4 |  | A lineman can only get through fifty to a hundred and fifty poles a day out of … [0]; From the ground with binoculars you can't see the top of the pole properly, the… [1]; The crew gets pulled off the patrol for storm work and trouble calls [2]; Nobody knows which poles on the circuit actually got checked [3] | The circuit takes months longer than it should |  |
| `16-pairio` | 1 | 4.25 | 5 / 4 |  | How fast it gets fixed depends on whether the one guy who's seen it before is o… [0]; The answer's buried in four hundred pages of OEM manual written for the people … [1]; After you get the line back up nobody writes down what the fault actually was [2]; The guy who knows it is the only place that fix lives [0]; Because nothing gets written down, the next tech who gets that machine has no h… [2, 3] | If he's on vacation the line just sits there down |  |
| `16-pairio` | 2 | 4.54+3.37 | 5 / 4 | yes | How fast it gets fixed depends on whether the one guy who's seen it before is o… [0]; The answer's buried in four hundred pages of OEM manual written for the people … [1]; After you get the line back up nobody writes down what the fault actually was [2]; The guy who knows it is the only place that fix lives [0]; The next tech who gets that machine has no history of it to look at [3] | If he's on vacation the line just sits there down |  |
| `16-pairio` | 3 | 3.83+3.48 | 5 / 4 | yes | How fast it gets fixed depends on whether the one guy who's seen it before is o… [0]; The answer is buried in four hundred pages of OEM manual written for the people… [1]; After you get the line back up nobody writes down what the fault actually was [2]; The guy who knows it is the only place that fix lives [0]; The next tech who gets that machine has no history of it to look at [3] | If he's on vacation the line just sits there down |  |
| `18-careforce` | 1 | 3.91 | 5 / 4 |  | The calls only get made in the gaps between front desk and intake, because the … [0]; Every patient has to be keyed in again in each system [1]; Because the systems don't talk, a patient booked in one is still sitting on the… [2]; Nobody gets a stretch of time to just work the list [0]; Nobody has time for the second and third try when it goes to voicemail [3] | A lot of the patients who are due never get booked |  |
| `18-careforce` | 2 | 4.14+4.11 | 6 / 4 | yes | The calls only get made in the gaps between front desk and intake, because the … [0]; Every patient has to be keyed in again in each system [1]; The systems don't talk to each other ?; A patient booked in one is still sitting on the list in the other [2]; Nobody gets a stretch of time to just work the list [0]; Nobody has time for the second and third try when it goes to voicemail [3] | A lot of the patients who are due never get booked |  |
| `18-careforce` | 3 | 4.61+4.53 | 6 / 4 | yes | The calls only get made in the gaps between front desk and intake, because the … [0]; Every patient has to be keyed in again in each system [1]; The systems don't talk to each other ?; A patient booked in one system is still sitting on the list in the other [2]; Nobody gets a stretch of time to just work the list [0]; Nobody has time for the second and third try when it goes to voicemail [3] | A lot of the patients who are due never get booked |  |
| `19-veles` | 1 | 3.87 | 6 / 5 |  | The pricing strategy is poorly documented [0]; The sheet, the slides, the CRM and the email all hold a different version of th… [1]; Approval goes through an email chain [2]; Leadership can't see how deals are actually being negotiated [3]; Nobody ever wrote down what a rep is allowed to give [0]; Every copy of the deal is typed separately ? | A new rep takes five to seven months to learn what they're allowed to offer; A quote waits days for someone to reply; T… |  |
| `19-veles` | 2 | 3.73 | 6 / 5 |  | The pricing strategy is poorly documented [0]; The sheet, the slides, the CRM and the email all hold a different version of th… [1]; Approval goes through an email chain [2]; Leadership can't see how deals are actually being negotiated [3]; Nobody ever wrote down what a rep is allowed to give [0]; Every copy of the deal is typed separately ? | A new rep takes five to seven months to learn what they're allowed to offer; A quote waits days for someone to reply; T… |  |
| `19-veles` | 3 | 5.25 | 6 / 5 |  | The pricing strategy is poorly documented [0]; The sheet, the slides, the CRM and the email all hold a different version of th… [1]; Approval goes through an email chain [2]; Leadership can't see how deals are actually being negotiated [3]; Nobody ever wrote down what a rep is allowed to give [0]; Every copy of the deal is typed separately ? | A new rep takes five to seven months to learn what they're allowed to offer; A quote waits days for someone to reply; T… |  |
| `20-lemma` | 1 | 3.71 | 4 / 4 |  | There's no alert on the agent doing its job badly [0]; Collecting the failing examples means reading through the traces one by one [1]; The fix is a prompt tweak by hand that might break something else [2]; Nothing tells them when the agent is quietly going wrong [0] | We usually find out from a customer, not from a dashboard; Nobody can say which version of the prompt was the one that … |  |
| `20-lemma` | 2 | 3.91 | 5 / 4 |  | There's no alert on the agent doing its job badly [0]; Collecting the failing examples means reading through the traces one by one [1]; The fix is a prompt tweak by hand that might break something else [2]; Nothing tells us when the agent is quietly going wrong [0]; Nobody can say which version of the prompt was the one that actually worked [3] | We usually find out from a customer, not from a dashboard |  |
| `20-lemma` | 3 | 4.25 | 5 / 4 |  | There's no alert on the agent doing its job badly [0]; Collecting the failing examples means reading through the traces one by one [1]; The fix is a prompt tweak by hand that might break something else [2]; Nothing tells them when the agent is quietly going wrong [0]; Every fix is a hand tweak ? | They usually find out from a customer, not from a dashboard; Nobody can say which version of the prompt was the one tha… |  |
| `payroll` | 1 | 2.83 | 2 / 2 |  | Errors are very hard to find [0]; Each big difference is worked out by hand [1] | The payroll run waits; Payroll processing takes a long time; It is prone to errors |  |
| `payroll` | 2 | 2.99 | 3 / 2 |  | Errors are very hard to find [0]; Each difference could be seasonality or an error [0]; Each big difference is worked out by hand [1] | The payroll run waits; Payroll processing takes a long time; It is prone to errors |  |
| `payroll` | 3 | 3.0 | 2 / 2 |  | Errors are very hard to find [0]; Each big difference is worked out by hand [1] | The payroll run waits; Payroll processing takes a long time; It is prone to errors |  |

## topics -- every case, every run

| case | run | s | grouping / expected | moved | fallback | headings (trade words) | excerpts refused |
|---|---|---|---|---|---|---|---|
| `09-karsa` | 1 | 4.83 | [[0, 3], [1], [2]] / [[0, 3], [1], [2]] |  |  | Dollars rationed at the counter ['dollar', 'ration']; No foreign currency account ['account', 'currency']; Trusting a stranger with money ['stranger'] |  |
| `09-karsa` | 2 | 5.3+7.17 | [[0, 3], [1], [2]] / [[0, 3], [1], [2]] |  |  | Dollars rationed at exchange companies ['dollar', 'exchang', 'ration']; No foreign currency account ['account', 'currency']; Trusting a stranger with the money ['stranger'] |  |
| `09-karsa` | 3 | 5.14 | [[0, 3], [1], [2]] / [[0, 3], [1], [2]] |  |  | Dollars rationed by exchange companies ['dollar', 'exchang', 'ration']; No foreign currency account ['account', 'currency']; Nobody holds the money in the middle  |  |
| `11-issen` | 1 | 3.5 | [[0], [1], [2], [3]] / [[0], [1], [2, 3]] |  |  | Tutors hard to schedule ['tutor']; Finding a tutor who clicks ['tutor']; Apps reward streaks, not conversation ['conversation', 'streak']; No answering aloud at speed  |  |
| `11-issen` | 2 | 3.21 | [[0], [1], [2], [3]] / [[0], [1], [2, 3]] |  |  | Tutors hard to schedule ['tutor']; Finding a tutor who clicks ['tutor']; Apps reward streaks, not conversation ['conversation', 'streak']; Never answering back at speed  |  |
| `11-issen` | 3 | 3.03 | [[0], [1], [2], [3]] / [[0], [1], [2, 3]] |  |  | Tutors hard to schedule ['tutor']; Finding a tutor who clicks ['tutor']; Apps reward streaks, not conversation ['conversation', 'streak']; No answering back at speed  |  |
| `12-transload` | 1 | 5.63+3.67 | [[0, 3], [1], [2]] / [[0], [1], [2, 3]] |  |  | Only a sample gets measured ['measur', 'sampl']; Billing off the shipper's paperwork ['paperwork', 'shipper']; Station is a forklift haul away ['forklift', 'haul', 'station'] |  |
| `12-transload` | 2 | 5.57 | [[0], [1], [2, 3]] / [[0], [1], [2, 3]] |  |  | Only a sample gets measured ['measur', 'sampl']; Billing trusts the shipper's size ['shipper']; Station is a forklift detour ['forklift', 'station'] |  |
| `12-transload` | 3 | 6.01+8.35 | [[0, 3], [1], [2]] / [[0], [1], [2, 3]] |  |  | Only a sample gets measured ['measur', 'sampl']; Billing off the shipper's size ['shipper']; Station across the dock ['station'] |  |
| `14-code-four` | 1 | 2.99+3.06 | [[0], [1], [2], [3]] / [[0, 3], [1, 2]] |  |  | Watching the whole footage back ['footag']; Same facts typed three times ; Clips split across systems ['clip']; Reports written next day from memory  |  |
| `14-code-four` | 2 | 3.02 | [[0], [1], [2], [3]] / [[0, 3], [1, 2]] |  |  | Watching the whole footage back ['footag']; Same facts typed three times ; Clips split across systems ['clip']; Reports written next day from memory  |  |
| `14-code-four` | 3 | 3.05+3.77 | [[0], [1], [2], [3]] / [[0, 3], [1, 2]] |  | YES | The officer has to sit and ; The forms want the same facts ['form']; Finding the right clip means logging ['clip']; The reports from the end of  | The officer has to sit and watch the whole video back to ty… (not one sentence); The forms want the same facts typed again in three places b… (not one sentence); Finding the right clip means logging into one system for th… (not one sentence); The reports from the end of the night get written the next … (not one sentence) |
| `15-voltair` | 1 | 3.04 | [[0], [1], [2], [3]] / [[0], [1], [2, 3]] |  |  | Few poles checked per day ['pol']; Pole tops hidden from the ground ['pol']; Patrol pulled off for storms ['patrol', 'storm']; No record of poles checked ['pol'] |  |
| `15-voltair` | 2 | 3.07 | [[0], [1], [2], [3]] / [[0], [1], [2, 3]] |  |  | Few poles covered in a day ['pol']; Pole tops hidden from the ground ['pol']; Patrol pulled off for storms ['patrol', 'storm']; No record of poles checked ['pol'] |  |
| `15-voltair` | 3 | 4.11 | [[0], [1], [2], [3]] / [[0], [1], [2, 3]] |  |  | Few poles covered per day ['pol']; Pole tops hidden from the ground ['pol']; Patrol pulled off for storms ['patrol', 'storm']; No record of poles checked ['pol'] |  |
| `16-pairio` | 1 | 2.7+3.38 | [[0], [1], [2, 3]] / [[0], [1], [2, 3]] |  |  | Fix depends on who is on shift ; Answers buried in OEM manuals ['manual', 'oem']; Fixes never written down  |  |
| `16-pairio` | 2 | 2.85+7.89 | [[0], [1], [2], [3]] / [[0], [1], [2, 3]] |  | YES | How fast it gets fixed depends ; The answer is buried in four ; Nobody writes down what the fault ['fault']; The next tech who gets that ['tech'] | How fast it gets fixed depends on whether the one person wh… (not one sentence); The answer is buried in four hundred pages of OEM manual wr… (not one sentence); Nobody writes down what the fault actually was (not one sentence); The next tech who gets that machine has no history of it to… (not one sentence) |
| `16-pairio` | 3 | 2.83+3.2 | [[0], [1], [2, 3]] / [[0], [1], [2, 3]] |  |  | Fix depends on who is on shift ; Answers buried in OEM manuals ['manual', 'oem']; Fixes never written down  |  |
| `18-careforce` | 1 | 5.82 | [[0, 3], [1], [2]] / [[0], [1, 2], [3]] |  |  | No time set aside for calls ; Keying patients in twice ['patient']; Booked patients stay on list ['book', 'list', 'patient'] |  |
| `18-careforce` | 2 | 4.88 | [[0, 3], [1], [2]] / [[0], [1, 2], [3]] |  |  | Calls squeezed into gaps ['gap']; Patients keyed in twice ['patient']; Booked patients stay on list ['book', 'list', 'patient'] |  |
| `18-careforce` | 3 | 4.32 | [[0, 3], [1, 2]] / [[0], [1, 2], [3]] |  |  | Calls squeezed into the gaps ['gap']; Systems that do not share patients ['patient'] |  |
| `19-veles` | 1 | 4.54 | [[0], [1, 4], [2], [3]] / [[0], [1, 4], [2], [3]] |  |  | Pricing strategy left undocumented ['pric']; Deal versions that drift apart ['deal']; Approval lost in email chains ['approval', 'email']; Leadership blind to negotiations ['leadership', 'negotiation'] |  |
| `19-veles` | 2 | 3.1+6.81 | [[0], [1, 4], [2], [3]] / [[0], [1, 4], [2], [3]] |  |  | Pricing strategy poorly documented ['pric']; One deal, four versions ['deal']; Approval lost in email ['approval', 'email']; Leadership blind to negotiation ['leadership', 'negotiation'] |  |
| `19-veles` | 3 | 3.77 | [[0], [1, 4], [2], [3]] / [[0], [1, 4], [2], [3]] |  |  | Pricing strategy poorly documented ['pric']; Versions of the deal drift apart ['deal']; Approval lost in email chains ['approval', 'email']; Leadership blind to negotiations ['leadership', 'negotiation'] |  |
| `20-lemma` | 1 | 3.61 | [[0], [1], [2], [3]] / [[0], [1], [2, 3]] |  |  | No alert on bad agent behavior ['alert']; Failing examples read trace by trace ['trac']; Hand tweaks that break other things ['tweak']; No record of the working prompt ['prompt'] |  |
| `20-lemma` | 2 | 4.58 | [[0], [1], [2], [3]] / [[0], [1], [2, 3]] |  |  | No alert on bad agent behavior ['alert']; Failing examples gathered by hand ; Prompt fixes that may break others ['prompt']; No record of working prompt version ['prompt'] |  |
| `20-lemma` | 3 | 3.69 | [[0], [1], [2], [3]] / [[0], [1], [2, 3]] |  |  | No alert on bad agent work ['alert']; Failing examples gathered by hand ; Prompt fixes that break other things ['prompt']; No record of what worked  |  |
| `payroll` | 1 | 2.94 | [[0], [1]] / [[0], [1]] |  |  | Errors hidden in the register ['register']; Big differences worked out by hand ['differenc'] |  |
| `payroll` | 2 | 2.27 | [[0], [1]] / [[0], [1]] |  |  | Errors hidden in the register ['register']; Differences worked out by hand ['differenc'] |  |
| `payroll` | 3 | 2.13 | [[0], [1]] / [[0], [1]] |  |  | Errors hidden in the register ['register']; Big differences worked out by hand ['differenc'] |  |

## match -- every phrasing, every run

`expect`: the topic's index, `none` (the same consequence of another mechanism, or their own) or `cost`. `read` the first read's `limits_hit` / own; `coded` the settled topics after the two (or three) codings.

| case | s | run | kind | expect | read hit / own | atoms (agreed) | coded | unsure | right | says |
|---|---|---|---|---|---|---|---|---|---|---|
| `09-karsa` | 0 | 1 | other-words | 0 | [0] / [] | 1 (1) | [0]  |  | yes | The man at the exchange counter said a hundred and fifty is… |
| `09-karsa` | 0 | 2 | other-words | 0 | [0] / [] | 1 (1) | [0]  |  | yes | The man at the exchange counter said a hundred and fifty is… |
| `09-karsa` | 0 | 3 | other-words | 0 | [0] / [] | 1 (1) | [0]  |  | yes | The man at the exchange counter said a hundred and fifty is… |
| `09-karsa` | 1 | 1 | other-words | 2 | [2] / [] | 1 (1) | [2]  |  | yes | On Binance I sent my rupees first and then the seller just … |
| `09-karsa` | 1 | 2 | other-words | 2 | [2] / [] | 1 (1) | [2]  |  | yes | On Binance I sent my rupees first and then the seller just … |
| `09-karsa` | 1 | 3 | other-words | 2 | [2] / [] | 1 (1) | [2]  |  | yes | On Binance I sent my rupees first and then the seller just … |
| `09-karsa` | 2 | 1 | other-words | 1 | [1] / [] | 1 (1) | [1]  |  | yes | My bank told me a dollar account is only for people with re… |
| `09-karsa` | 2 | 2 | other-words | 1 | [1] / [] | 1 (1) | [1]  |  | yes | My bank told me a dollar account is only for people with re… |
| `09-karsa` | 2 | 3 | other-words | 1 | [1] / [] | 1 (1) | [1]  |  | yes | My bank told me a dollar account is only for people with re… |
| `09-karsa` | 3 | 1 | other-mechanism | none | [] / ["his transfer got held in the bank's checks"] | 1 (1) | [] ["his transfer got held in the bank's c… |  | yes | My cousin in Dubai was going to send dollars back for me, b… |
| `09-karsa` | 3 | 2 | other-mechanism | none | [] / ["his transfer got held in the bank's checks"] | 1 (1) | [] ["his transfer got held in the bank's c… |  | yes | My cousin in Dubai was going to send dollars back for me, b… |
| `09-karsa` | 3 | 3 | other-mechanism | none | [] / ["cousin's transfer got held in the bank's checks… | 1 (1) | [] ["cousin's transfer got held in the ban… |  | yes | My cousin in Dubai was going to send dollars back for me, b… |
| `09-karsa` | 4 | 1 | cost | cost | [] / [] | 0 (0) | []  |  | yes | By the time I had the dollars the rupee had dropped again, … |
| `09-karsa` | 4 | 2 | cost | cost | [] / [] | 0 (0) | []  |  | yes | By the time I had the dollars the rupee had dropped again, … |
| `09-karsa` | 4 | 3 | cost | cost | [] / [] | 0 (0) | []  |  | yes | By the time I had the dollars the rupee had dropped again, … |
| `11-issen` | 0 | 1 | other-words | 0 | [0] / [] | 1 (1) | [0]  |  | yes | My tutor's in Osaka and her open slots were all around four… |
| `11-issen` | 0 | 2 | other-words | 0 | [0] / [] | 1 (1) | [0]  |  | yes | My tutor's in Osaka and her open slots were all around four… |
| `11-issen` | 0 | 3 | other-words | 0 | [0] / [] | 1 (1) | [0]  |  | yes | My tutor's in Osaka and her open slots were all around four… |
| `11-issen` | 1 | 1 | other-words | 2 | [2] / [] | 1 (0) | [] ["didn't say a single word out loud"] |  | **no** | So I did my lesson on the app, kept the streak going, and d… |
| `11-issen` | 1 | 2 | other-words | 2 | [2] / [] | 1 (1) | [2]  |  | yes | So I did my lesson on the app, kept the streak going, and d… |
| `11-issen` | 1 | 3 | other-words | 2 | [2] / [] | 1 (1) | [2]  |  | yes | So I did my lesson on the app, kept the streak going, and d… |
| `11-issen` | 2 | 1 | other-mechanism | none | [] / ['too self-conscious to talk out loud with roomma… | 1 (1) | [] ['too self-conscious to talk out loud w… |  | yes | My roommate was home and I get too self-conscious to talk o… |
| `11-issen` | 2 | 2 | other-mechanism | none | [] / ['too self-conscious to talk out loud with roomma… | 1 (1) | [] ['too self-conscious to talk out loud w… |  | yes | My roommate was home and I get too self-conscious to talk o… |
| `11-issen` | 2 | 3 | other-mechanism | none | [] / ['too self-conscious to talk out loud with roomma… | 1 (1) | [] ['too self-conscious to talk out loud w… |  | yes | My roommate was home and I get too self-conscious to talk o… |
| `11-issen` | 3 | 1 | cost | cost | [] / [] | 0 (0) | []  |  | yes | So that's another week gone, and honestly my speaking is go… |
| `11-issen` | 3 | 2 | cost | cost | [] / [] | 0 (0) | []  |  | yes | So that's another week gone, and honestly my speaking is go… |
| `11-issen` | 3 | 3 | cost | cost | [] / [] | 0 (0) | []  |  | yes | So that's another week gone, and honestly my speaking is go… |
| `12-transload` | 0 | 1 | other-words | 0 | [0] / [] | 1 (1) | [0]  |  | yes | We got maybe a dozen pallets through the frame all night ou… |
| `12-transload` | 0 | 2 | other-words | 0 | [0] / [] | 1 (1) | [0]  |  | yes | We got maybe a dozen pallets through the frame all night ou… |
| `12-transload` | 0 | 3 | other-words | 0 | [0] / [] | 1 (1) | [0]  |  | yes | We got maybe a dozen pallets through the frame all night ou… |
| `12-transload` | 1 | 1 | other-words | 1 | [1] / [] | 1 (1) | [1]  |  | yes | Half these shippers put a standard skid size on the BOL whe… |
| `12-transload` | 1 | 2 | other-words | 1 | [1] / [] | 1 (1) | [1]  |  | yes | Half these shippers put a standard skid size on the BOL whe… |
| `12-transload` | 1 | 3 | other-words | 1 | [1] / [] | 1 (1) | [1]  |  | yes | Half these shippers put a standard skid size on the BOL whe… |
| `12-transload` | 2 | 1 | other-words | 2 | [2] / [] | 1 (1) | [2]  |  | yes | Every time I want something cubed somebody has to drive it … |
| `12-transload` | 2 | 2 | other-words | 2 | [2] / [] | 1 (1) | [2]  |  | yes | Every time I want something cubed somebody has to drive it … |
| `12-transload` | 2 | 3 | other-words | 2 | [2] / [] | 1 (1) | [2]  |  | yes | Every time I want something cubed somebody has to drive it … |
| `12-transload` | 3 | 1 | other-mechanism | none | [1] / ['frame kept misreading the big crated stuff'] | 2 (2) | [1] ['frame kept misreading the big crated … |  | **no** | The frame kept misreading the big crated stuff, reading the… |
| `12-transload` | 3 | 2 | other-mechanism | none | [1] / ['frame kept misreading the big crated stuff'] | 2 (2) | [1] ['frame kept misreading the big crated … |  | **no** | The frame kept misreading the big crated stuff, reading the… |
| `12-transload` | 3 | 3 | other-mechanism | none | [1] / ['frame kept misreading the big crated stuff'] | 2 (2) | [1] ['frame kept misreading the big crated … |  | **no** | The frame kept misreading the big crated stuff, reading the… |
| `12-transload` | 4 | 1 | cost | cost | [] / [] | 0 (0) | []  |  | yes | A trailer sat at door nine for forty minutes on the last of… |
| `12-transload` | 4 | 2 | cost | cost | [] / [] | 0 (0) | []  |  | yes | A trailer sat at door nine for forty minutes on the last of… |
| `12-transload` | 4 | 3 | cost | cost | [] / [] | 0 (0) | []  |  | yes | A trailer sat at door nine for forty minutes on the last of… |
| `14-code-four` | 0 | 1 | other-words | 0 | [0] / [] | 1 (1) | [0]  |  | yes | I had to scrub through forty minutes of body-cam just to ge… |
| `14-code-four` | 0 | 2 | other-words | 0 | [0] / [] | 1 (1) | [0]  |  | yes | I had to scrub through forty minutes of body-cam just to ge… |
| `14-code-four` | 0 | 3 | other-words | 0 | [0] / [] | 1 (1) | [0]  |  | yes | I had to scrub through forty minutes of body-cam just to ge… |
| `14-code-four` | 1 | 1 | other-words | 1 | [1] / [] | 1 (1) | [1]  |  | yes | I typed his name, date of birth and address into the RMS, t… |
| `14-code-four` | 1 | 2 | other-words | 1 | [1] / [] | 1 (1) | [1]  |  | yes | I typed his name, date of birth and address into the RMS, t… |
| `14-code-four` | 1 | 3 | other-words | 1 | [1] / [] | 1 (1) | [1]  |  | yes | I typed his name, date of birth and address into the RMS, t… |
| `14-code-four` | 2 | 1 | other-mechanism | none | [] / ['narrative format changed and nobody told us', '… | 2 (2) | [] ['narrative format changed and nobody t… |  | yes | Sergeant kicked it back twice because the narrative format … |
| `14-code-four` | 2 | 2 | other-mechanism | none | [] / ['narrative format changed and nobody told us', '… | 2 (2) | [] ['narrative format changed and nobody t… |  | yes | Sergeant kicked it back twice because the narrative format … |
| `14-code-four` | 2 | 3 | other-mechanism | none | [] / ['narrative format changed and nobody told us', '… | 2 (2) | [] ['narrative format changed and nobody t… |  | yes | Sergeant kicked it back twice because the narrative format … |
| `14-code-four` | 3 | 1 | cost | cost | [] / [] | 0 (0) | []  |  | yes | I was still in the lot an hour after shift ended, on my own… |
| `14-code-four` | 3 | 2 | cost | cost | [] / [] | 0 (0) | []  |  | yes | I was still in the lot an hour after shift ended, on my own… |
| `14-code-four` | 3 | 3 | cost | cost | [] / [] | 0 (0) | []  |  | yes | I was still in the lot an hour after shift ended, on my own… |
| `15-voltair` | 0 | 1 | other-words | 1 | [1] / [] | 1 (1) | [1]  |  | yes | Half the time you're squinting up into the sun and you hone… |
| `15-voltair` | 0 | 2 | other-words | 1 | [1] / [] | 1 (1) | [1]  |  | yes | Half the time you're squinting up into the sun and you hone… |
| `15-voltair` | 0 | 3 | other-words | 1 | [1] / [] | 1 (1) | [1]  |  | yes | Half the time you're squinting up into the sun and you hone… |
| `15-voltair` | 1 | 1 | other-words | 2 | [2] / [] | 1 (1) | [2]  |  | yes | Two days in they yanked us for a storm callout down south a… |
| `15-voltair` | 1 | 2 | other-words | 2 | [2] / [] | 1 (1) | [2]  |  | yes | Two days in they yanked us for a storm callout down south a… |
| `15-voltair` | 1 | 3 | other-words | 2 | [2] / [] | 1 (1) | [2]  |  | yes | Two days in they yanked us for a storm callout down south a… |
| `15-voltair` | 2 | 1 | other-mechanism | none | [] / ["poles in pasture with a bull didn't get looked … | 1 (1) | [] ["poles in pasture with a bull didn't g… |  | yes | A good stretch of that line runs through a fenced pasture w… |
| `15-voltair` | 2 | 2 | other-mechanism | none | [] / ['fenced pasture with a bull, poles not looked at… | 1 (1) | [] ['fenced pasture with a bull, poles not… |  | yes | A good stretch of that line runs through a fenced pasture w… |
| `15-voltair` | 2 | 3 | other-mechanism | none | [] / ["pasture with a bull, poles didn't get looked at… | 1 (1) | [] ["pasture with a bull, poles didn't get… |  | yes | A good stretch of that line runs through a fenced pasture w… |
| `15-voltair` | 3 | 1 | cost | cost | [] / [] | 0 (0) | []  |  | yes | That run cost us a couple grand in truck time and overtime. |
| `15-voltair` | 3 | 2 | cost | cost | [] / [] | 0 (0) | []  |  | yes | That run cost us a couple grand in truck time and overtime. |
| `15-voltair` | 3 | 3 | cost | cost | [] / [] | 0 (0) | []  |  | yes | That run cost us a couple grand in truck time and overtime. |
| `16-pairio` | 0 | 1 | other-words | 1 | [1] / [] | 1 (1) | [1]  |  | yes | The book for that packer is a binder the size of a phone bo… |
| `16-pairio` | 0 | 2 | other-words | 1 | [1] / [] | 1 (1) | [1]  |  | yes | The book for that packer is a binder the size of a phone bo… |
| `16-pairio` | 0 | 3 | other-words | 1 | [1] / [] | 1 (1) | [1]  |  | yes | The book for that packer is a binder the size of a phone bo… |
| `16-pairio` | 1 | 1 | other-words | 0 | [0] / [] | 1 (1) | [0]  |  | yes | Only one of the day-shift guys has ever fixed that drive an… |
| `16-pairio` | 1 | 2 | other-words | 0 | [0] / [] | 1 (1) | [0]  |  | yes | Only one of the day-shift guys has ever fixed that drive an… |
| `16-pairio` | 1 | 3 | other-words | 0 | [0] / [] | 1 (1) | [0]  |  | yes | Only one of the day-shift guys has ever fixed that drive an… |
| `16-pairio` | 2 | 1 | other-words | 2 | [2] / [] | 1 (1) | [2]  |  | yes | Turns out we'd had the exact same fault in March, but whoev… |
| `16-pairio` | 2 | 2 | other-words | 2 | [2] / [] | 1 (1) | [2]  |  | yes | Turns out we'd had the exact same fault in March, but whoev… |
| `16-pairio` | 2 | 3 | other-words | 2 | [2] / [] | 1 (1) | [2]  |  | yes | Turns out we'd had the exact same fault in March, but whoev… |
| `16-pairio` | 3 | 1 | other-mechanism | none | [] / ["replacement prox sensor wasn't in the crib"] | 1 (1) | [] ["replacement prox sensor wasn't in the… |  | yes | Then the replacement prox sensor wasn't in the crib, so we … |
| `16-pairio` | 3 | 2 | other-mechanism | none | [] / ["replacement prox sensor wasn't in the crib"] | 1 (1) | [] ["replacement prox sensor wasn't in the… |  | yes | Then the replacement prox sensor wasn't in the crib, so we … |
| `16-pairio` | 3 | 3 | other-mechanism | none | [] / ["replacement sensor wasn't in the crib"] | 1 (1) | [] ["replacement sensor wasn't in the crib… |  | yes | Then the replacement prox sensor wasn't in the crib, so we … |
| `16-pairio` | 4 | 1 | cost | cost | [] / [] | 0 (0) | []  |  | yes | Line was down a little over five hours, that's most of a sh… |
| `16-pairio` | 4 | 2 | cost | cost | [] / [] | 0 (0) | []  |  | yes | Line was down a little over five hours, that's most of a sh… |
| `16-pairio` | 4 | 3 | cost | cost | [] / [] | 0 (0) | []  |  | yes | Line was down a little over five hours, that's most of a sh… |
| `18-careforce` | 0 | 1 | other-words | 0 | [0] / [] | 1 (1) | [0]  |  | yes | I got maybe six calls in all day because every time I picke… |
| `18-careforce` | 0 | 2 | other-words | 0 | [0] / [] | 1 (1) | [0]  |  | yes | I got maybe six calls in all day because every time I picke… |
| `18-careforce` | 0 | 3 | other-words | 0 | [0] / [] | 1 (1) | [0]  |  | yes | I got maybe six calls in all day because every time I picke… |
| `18-careforce` | 1 | 1 | other-words | 1 | [1] / [] | 1 (1) | [1]  |  | yes | I booked a lady in the scheduling portal and then had to ty… |
| `18-careforce` | 1 | 2 | other-words | 1 | [1] / [] | 1 (1) | [1]  |  | yes | I booked a lady in the scheduling portal and then had to ty… |
| `18-careforce` | 1 | 3 | other-words | 1 | [1] / [] | 1 (1) | [1]  |  | yes | I booked a lady in the scheduling portal and then had to ty… |
| `18-careforce` | 2 | 1 | other-words | 2 | [2] / [] | 1 (1) | [2]  |  | yes | Most of them went to voicemail and I just never got back ar… |
| `18-careforce` | 2 | 2 | other-words | 2 | [2] / [] | 1 (1) | [2]  |  | yes | Most of them went to voicemail and I just never got back ar… |
| `18-careforce` | 2 | 3 | other-words | 2 | [2] / [] | 1 (1) | [2]  |  | yes | Most of them went to voicemail and I just never got back ar… |
| `18-careforce` | 3 | 1 | other-mechanism | none | [] / ['phone numbers disconnected or wrong, nobody to … | 1 (1) | [] ['phone numbers disconnected or wrong, … |  | yes | A bunch of the phone numbers on that list were disconnected… |
| `18-careforce` | 3 | 2 | other-mechanism | none | [] / ['phone numbers disconnected or wrong, nobody to … | 1 (1) | [] ['phone numbers disconnected or wrong, … |  | yes | A bunch of the phone numbers on that list were disconnected… |
| `18-careforce` | 3 | 3 | other-mechanism | none | [] / ['phone numbers disconnected or wrong, nobody to … | 1 (1) | [] ['phone numbers disconnected or wrong, … |  | yes | A bunch of the phone numbers on that list were disconnected… |
| `18-careforce` | 4 | 1 | cost | cost | [] / [] | 0 (0) | []  |  | yes | We ended the week with something like thirty overdue screen… |
| `18-careforce` | 4 | 2 | cost | cost | [] / [] | 0 (0) | []  |  | yes | We ended the week with something like thirty overdue screen… |
| `18-careforce` | 4 | 3 | cost | cost | [] / [] | 0 (0) | []  |  | yes | We ended the week with something like thirty overdue screen… |
| `19-veles` | 0 | 1 | other-words | 2 | [2] / [] | 1 (1) | [2]  |  | yes | I put the discount request on a thread to my VP and the CFO… |
| `19-veles` | 0 | 2 | other-words | 2 | [2] / [] | 1 (1) | [2]  |  | yes | I put the discount request on a thread to my VP and the CFO… |
| `19-veles` | 0 | 3 | other-words | 2 | [2] / [] | 1 (1) | [2]  |  | yes | I put the discount request on a thread to my VP and the CFO… |
| `19-veles` | 1 | 1 | other-words | 0 | [0] / [] | 2 (2) | [0]  |  | yes | Nobody could tell me if I was even allowed to throw in the … |
| `19-veles` | 1 | 2 | other-words | 0 | [0] / [] | 1 (1) | [0]  |  | yes | Nobody could tell me if I was even allowed to throw in the … |
| `19-veles` | 1 | 3 | other-words | 0 | [0] / [] | 1 (1) | [0]  |  | yes | Nobody could tell me if I was even allowed to throw in the … |
| `19-veles` | 2 | 1 | other-words | 1 | [1] / [] | 1 (1) | [1]  |  | yes | The deck said fifteen percent off but the CRM still had the… |
| `19-veles` | 2 | 2 | other-words | 1 | [1] / [] | 1 (1) | [1]  |  | yes | The deck said fifteen percent off but the CRM still had the… |
| `19-veles` | 2 | 3 | other-words | 1 | [1] / [] | 1 (1) | [1]  |  | yes | The deck said fifteen percent off but the CRM still had the… |
| `19-veles` | 3 | 1 | other-mechanism | none | [] / ['procurement had a hard rule on payment terms'] | 1 (1) | [] ['procurement had a hard rule on paymen… |  | yes | We lost it in the end because their procurement had a hard … |
| `19-veles` | 3 | 2 | other-mechanism | none | [] / ["procurement's hard rule on payment terms we cou… | 1 (1) | [] ["procurement's hard rule on payment te… |  | yes | We lost it in the end because their procurement had a hard … |
| `19-veles` | 3 | 3 | other-mechanism | none | [] / ['procurement had a hard rule on payment terms'] | 1 (1) | [] ['procurement had a hard rule on paymen… |  | yes | We lost it in the end because their procurement had a hard … |
| `19-veles` | 4 | 1 | cost | cost | [] / [] | 0 (0) | []  |  | yes | That one slipped a whole quarter, which took a real bite ou… |
| `19-veles` | 4 | 2 | cost | cost | [] / [] | 0 (0) | []  |  | yes | That one slipped a whole quarter, which took a real bite ou… |
| `19-veles` | 4 | 3 | cost | cost | [] / [] | 0 (0) | []  |  | yes | That one slipped a whole quarter, which took a real bite ou… |
| `20-lemma` | 0 | 1 | other-words | 0 | [0] / [] | 1 (1) | [0]  |  | yes | We only knew because a customer posted a screenshot in our … |
| `20-lemma` | 0 | 2 | other-words | 0 | [0] / [] | 1 (1) | [0]  |  | yes | We only knew because a customer posted a screenshot in our … |
| `20-lemma` | 0 | 3 | other-words | 0 | [0] / [] | 1 (1) | [0]  |  | yes | We only knew because a customer posted a screenshot in our … |
| `20-lemma` | 1 | 1 | other-words | 2 | [2] / [] | 1 (0) | [] ['it started refusing a bunch of normal… |  | **no** | I changed two lines in the system prompt, shipped it, and t… |
| `20-lemma` | 1 | 2 | other-words | 2 | [2] / [] | 1 (1) | [2]  |  | yes | I changed two lines in the system prompt, shipped it, and t… |
| `20-lemma` | 1 | 3 | other-words | 2 | [2] / [] | 1 (1) | [2]  |  | yes | I changed two lines in the system prompt, shipped it, and t… |
| `20-lemma` | 2 | 1 | other-mechanism | none | [] / ['refunds API changed response format without tel… | 1 (1) | [] ['refunds API changed response format w… |  | yes | The real cause was the refunds API changing its response fo… |
| `20-lemma` | 2 | 2 | other-mechanism | none | [] / ['refunds API changed response format without tel… | 1 (1) | [] ['refunds API changed response format w… |  | yes | The real cause was the refunds API changing its response fo… |
| `20-lemma` | 2 | 3 | other-mechanism | none | [] / ['refunds API changed response format without tel… | 1 (1) | [] ['refunds API changed response format w… |  | yes | The real cause was the refunds API changing its response fo… |
| `20-lemma` | 3 | 1 | cost | cost | [] / [] | 0 (0) | []  |  | yes | That cost me most of a day, and two customers asked to get … |
| `20-lemma` | 3 | 2 | cost | cost | [] / [] | 0 (0) | []  |  | yes | That cost me most of a day, and two customers asked to get … |
| `20-lemma` | 3 | 3 | cost | cost | [] / [] | 0 (0) | []  |  | yes | That cost me most of a day, and two customers asked to get … |
| `payroll` | 0 | 1 | other-words | 0 | [0] / [] | 1 (1) | [0]  |  | yes | Half the lines that jumped were just the holiday overtime a… |
| `payroll` | 0 | 2 | other-words | 0 | [0] / [] | 1 (1) | [0]  |  | yes | Half the lines that jumped were just the holiday overtime a… |
| `payroll` | 0 | 3 | other-words | 0 | [0] / [] | 1 (1) | [0]  |  | yes | Half the lines that jumped were just the holiday overtime a… |
| `payroll` | 1 | 1 | other-words | 1 | [1] / [] | 1 (1) | [1]  |  | yes | I ended up going down every line over a hundred dollars wit… |
| `payroll` | 1 | 2 | other-words | 1 | [1] / [] | 1 (1) | [1]  |  | yes | I ended up going down every line over a hundred dollars wit… |
| `payroll` | 1 | 3 | other-words | 1 | [1] / [] | 1 (1) | [1]  |  | yes | I ended up going down every line over a hundred dollars wit… |
| `payroll` | 2 | 1 | other-mechanism | none | [] / ['direct deposit bounced, HR never sent new bank … | 1 (1) | [] ['direct deposit bounced, HR never sent… |  | yes | One guy's direct deposit bounced because his bank details c… |
| `payroll` | 2 | 2 | other-mechanism | none | [] / ['direct deposit bounced, HR never sent new bank … | 1 (1) | [] ['direct deposit bounced, HR never sent… |  | yes | One guy's direct deposit bounced because his bank details c… |
| `payroll` | 2 | 3 | other-mechanism | none | [] / ['direct deposit bounced, HR never sent new bank … | 1 (1) | [] ['direct deposit bounced, HR never sent… |  | yes | One guy's direct deposit bounced because his bank details c… |
| `payroll` | 3 | 1 | cost | cost | [] / [] | 0 (0) | []  |  | yes | The file didn't go to the bank till the next morning. |
| `payroll` | 3 | 2 | cost | cost | [] / [] | 0 (0) | []  |  | yes | The file didn't go to the bank till the next morning. |
| `payroll` | 3 | 3 | cost | cost | [] / [] | 0 (0) | []  |  | yes | The file didn't go to the bank till the next morning. |

