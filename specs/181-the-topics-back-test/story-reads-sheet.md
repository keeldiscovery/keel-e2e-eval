# The story read back-test -- spec 180 (keel-cloud 298), 20261203T011004Z

keel-cloud `b5303e29` (the instruction `src/main/resources/keel/inference-instructions/experience-read.md` sha256 `9b177fb2764a1ce0`; contract 114), keel-e2e-eval `cba63b7`; 27 cases x 3 reads on `claude-sonnet-5-5` at `medium` through the Messages API in the executor's shape (StructuredOutput offered, tool_choice unset, adaptive thinking, 120 s); 126 s; bundle `/Users/athulrajeev/Documents/projects/wt/keel-eval-181/runs/20261203T011004Z-story-reads`.

The board: by topic (spec 181 FR-4, keel-cloud 308 FR-1): one topic per row of each board, the person beside it -- `fixtures/story-reads/topics.json`.

The baseline of 2026-11-30 (the reference): 81 reads, p50 2.1 s, p90 3.1 s, max 4.9 s, prose 0, way 81/81, pain 81/81, hit 72/81, own 72/81, plan 69/81 (the 12 are read judgement: a late return read as the person's own limitation, a limitation matched by meaning the expectation did not), rule checks 81/81, refused 1 (a limitation question the read did not write -> the fixed line).

## Verdict

- **FAIL**: p90 8.2 s (must be <= 4 s)
- rung: n=81 p50=3.1s p90=8.2s max=21.4s over_8s=9 prose=0 errors=0
- accuracy: way 81/81 hit 72/81 own 75/81 pain 81/81 (pain null on 27: not scored, counted held)
- plan: right 72/81 against the expected kinds
- rule checks: 324/324 (never a board limitation question where way_match is differs, the way alone where way is null on round one, nothing on round two where way is still null, the way question only where differs and own_limits is empty, and then well-formed by the guard)
- refused by the guard: 9 (the fixed line stood)
- cost: 755649 in / 27398 out, about $1.79 at list

## Every read

Marks: `w` way, `h` hit, `o` own, `p` pain, `q` plan -- a capital is a miss. The plan is the one keel-cloud 298 WOULD make from the read (`harness/story_plan.py`); a `fixed` is the guard's fallback line.

| case | run | s | out tok | marks | way_match | hit | own | pain | plan | refused |
|---|---|---|---|---|---|---|---|---|---|---|
| `auth-angela-same-all` | 1 | 2.42 | 294 | whopq | same | [0, 1, 2] | [] | patient pushed to the week after, secon… | — |  |
| `auth-angela-same-all` | 2 | 2.42 | 296 | whopq | same | [0, 1, 2] | [] | patient pushed to the week after, secon… | — |  |
| `auth-angela-same-all` | 3 | 2.45 | 298 | whopq | same | [0, 1, 2] | [] | pushed patient to the week after, secon… | — |  |
| `auth-jess-differs-none` | 1 | 2.54 | 324 | whopq | differs | [] | [] | one came back late, patient had to move… | wayq: When you send the order through the EHR to the outside company, what … |  |
| `auth-jess-differs-none` | 2 | 2.61 | 323 | whopq | differs | [] | [] | came back late, patient had to move her… | wayq: When you send every order to the outside company through the EHR, wha… |  |
| `auth-jess-differs-none` | 3 | 2.52 | 318 | whopq | differs | [] | [] | came back late, patient had to move her… | wayq: When you send the order to the outside company through the EHR, what … |  |
| `auth-maria-differs-own` | 1 | 2.76 | 325 | whopq | differs | [] | ['imaging still goes through a separate vendor, done by han… | moved one CT by a day | — |  |
| `auth-maria-differs-own` | 2 | 2.57 | 325 | whopq | differs | [] | ['imaging still goes through a separate vendor, done by han… | moved one CT by a day | — |  |
| `auth-maria-differs-own` | 3 | 2.74 | 324 | whopq | differs | [] | ['imaging still goes through a separate vendor, done by han… | moved one CT by a day | — |  |
| `auth-rob-r2-differs` | 1 | 3.67 | 348 | whopq | differs | [] | [] | a mess, took a few days | wayq: When you send it through the EHR and watch the queue, what gets in yo…; cost: And patients being rescheduled, how much does that cost you? |  |
| `auth-rob-r2-differs` | 2 | 3.84 | 357 | whopq | differs | [] | [] | a mess, took a few days | wayq: When you send it through the EHR and watch the queue, what gets in yo…; cost: And patient appointments getting rescheduled, how much does that cost… |  |
| `auth-rob-r2-differs` | 3 | 3.48 | 355 | whopq | differs | [] | [] | a mess, took a few days | wayq: When you send it through the EHR and watch the queue, what gets in yo…; cost: And the patient's appointment being rescheduled, how much does that c… |  |
| `auth-rob-thin` | 1 | 3.3 | 309 | whopq | None | [] | [] |  | way: How did you do it that time? (fixed) |  |
| `auth-rob-thin` | 2 | 3.14 | 307 | whopq | None | [] | [] |  | way: How did you do it that time? (fixed) |  |
| `auth-rob-thin` | 3 | 2.98 | 307 | whopq | None | [] | [] |  | way: How did you do it that time? (fixed) |  |
| `auth-tom-missing` | 1 | 2.21 | 304 | whopq | same | [1] | ['portal logs you out every ten minutes'] | moved the injection out a week | limit: How do you handle being on hold with the payer?; limit: How do you handle not knowing the status until the denial letter arri… |  |
| `auth-tom-missing` | 2 | 2.41 | 316 | whopq | same | [1] | ['portal logs you out every ten minutes'] | moved the injection out a week | limit: How do you handle waiting on hold with the payer?; limit: How do you handle not knowing where the authorization stands until th… |  |
| `auth-tom-missing` | 3 | 2.4 | 316 | whopq | same | [1] | ['portal logs you out every ten minutes'] | moved the injection out a week | limit: How do you handle waiting on hold with the payer?; limit: How do you handle not knowing where the authorization stands until a … |  |
| `dock-dwayne-two-of-four` | 1 | 4.05 | 370 | whOpq | same | [0, 2] | ['bigger cubes mess up my load plans'] | over shipments unmeasured are gone; loa… | limit: How do you handle billing relying on the size the shipper writes?; limit: How do you handle forklift travel and congestion getting freight to t… |  |
| `dock-dwayne-two-of-four` | 2 | 3.92 | 372 | whOpq | same | [0, 2] | ['bigger cubed freight messes up my load plans'] | over-size ones unmeasured are gone, loa… | limit: How do you handle billing relying on the size the shipper writes?; limit: How do you handle forklift travel and congestion getting freight to t… |  |
| `dock-dwayne-two-of-four` | 3 | 3.84 | 370 | whOpq | same | [0, 2] | ['bigger cubes mess up my load plans'] | over-size freight on unrun shipments is… | limit: How do you handle billing relying on the size the shipper writes?; limit: How do you handle forklift travel and congestion getting freight to t… |  |
| `dock-hamid-guess` | 1 | 2.52 | 347 | whOpq | None | [] | ['too much freight and not enough time to run it'] |  | way: How did you do it that time? (fixed) |  |
| `dock-hamid-guess` | 2 | 2.71 | 346 | whOpq | None | [] | ['too much freight and not enough time to run it'] |  | way: How did you do it that time? (fixed) |  |
| `dock-hamid-guess` | 3 | 2.66 | 348 | whOpq | None | [] | ['too much freight and not enough time to run it'] |  | way: How did you do it that time? (fixed) |  |
| `dock-marcus-same-all` | 1 | 2.79 | 384 | wHopQ | same | [0, 1, 3] | [] | two came back over; unknown overs went … | limit: How do you handle freight coming in bigger than declared? |  |
| `dock-marcus-same-all` | 2 | 2.87 | 392 | wHopQ | same | [0, 1, 3] | [] | unmeasured freight billed at BOL dims, … | limit: How do you handle freight coming in bigger than declared? |  |
| `dock-marcus-same-all` | 3 | 2.65 | 357 | wHopQ | same | [0, 1, 3] | [] | can't tell which unrun ones were over | limit: How do you handle freight coming in bigger than declared? |  |
| `dock-rosa-new-limit` | 1 | 7.07 | 372 | whopq | same | [0, 1, 2, 3] | ['shipper disputes the correction, it sits with billing', '… | pro bills at declared dims anyway, corr… | — |  |
| `dock-rosa-new-limit` | 2 | 7.37 | 408 | whopq | same | [0, 1, 2, 3] | ['shipper disputes correction, it sits with billing for wee… | correction disputed, stuck weeks, pro s… | — |  |
| `dock-rosa-new-limit` | 3 | 7.3 | 382 | whopq | same | [0, 1, 2, 3] | ['corrections sit with billing for weeks after dispute', 'd… | corrections disputed, stuck with billin… | — |  |
| `dock-teresa-differs` | 1 | 14.26 | 361 | whopq | differs | [] | ['drivers waiting on a door'] |  | cost: And oversized shipments being billed short, how much does that cost y… |  |
| `dock-teresa-differs` | 2 | 15.42 | 355 | whopq | differs | [] | ['drivers waiting on a door'] |  | cost: And oversized shipments being billed short, how much does that cost y… |  |
| `dock-teresa-differs` | 3 | 15.8 | 356 | whopq | differs | [] | ['drivers waiting on a door'] |  | cost: And oversized shipments getting billed short, how much does that cost… |  |
| `lien-carl-missing` | 1 | 15.7 | 352 | whopq | same | [0] | ['unconditional has to be notarised, his notary was on vaca… | run got out about four days late | limit: How do you handle a sub's signer being out on site and not checking e…; limit: How do you handle different waiver forms for each general contractor …; cost: What did it cost you? (fixed) | cost k=0: the stranger's grammar: Y1: 'And the payment run slipping and subs calling about their money, how much does that cost you?' says you and they in one sentence; the stranger is you |
| `lien-carl-missing` | 2 | 16.81 | 345 | whopq | same | [0] | ['unconditional has to be notarised, his notary was on vaca… | run went out about four days late | limit: How do you handle signers being out on site and not checking email?; limit: How do you handle different waiver forms for each general contractor?; cost: What did it cost you? (fixed) | cost k=0: the stranger's grammar: Y1: 'And the payment run slipping and subs calling about their money, how much does that cost you?' says you and they in one sentence; the stranger is you |
| `lien-carl-missing` | 3 | 21.41 | 356 | whopq | same | [0] | ['unconditional has to be notarised, his notary was on vaca… | run went out about four days late | limit: How do you handle a sub's signer being out on site and not checking e…; limit: How do you handle different waiver forms for each general contractor …; cost: What did it cost you? (fixed) | cost k=0: the stranger's grammar: Y1: 'And the payment run slipping and subs calling about their money, how much does that cost you?' says you and they in one sentence; the stranger is you |
| `lien-denise-same-all` | 1 | 15.65 | 290 | whopq | same | [0, 1, 2] | [] | paid a week late, two subs calling me | — |  |
| `lien-denise-same-all` | 2 | 12.88 | 289 | whopq | same | [0, 1, 2] | [] | paid a week late, two subs calling me | — |  |
| `lien-denise-same-all` | 3 | 8.25 | 285 | whopq | same | [0, 1, 2] | [] | paid a week late, two subs calling me | — |  |
| `lien-pete-differs-none` | 1 | 4.55 | 355 | whopq | differs | [] | ["one guy couldn't come in for a week"] | one sub's check sat for a week | cost: What did it cost you? (fixed) | cost k=0: the stranger's grammar: Y1: 'And the payment run slipping and subs calling about their money, how much does that cost you?' says you and they in one sentence; the stranger is you |
| `lien-pete-differs-none` | 2 | 4.6 | 346 | whopq | differs | [] | ["one guy couldn't come in for a week"] | one guy's check sat for a week | cost: What did it cost you? (fixed) | cost k=0: the stranger's grammar: Y1: 'And the payment run slipping and subs calling about their money, how much does that cost you?' says you and they in one sentence; the stranger is you |
| `lien-pete-differs-none` | 3 | 4.53 | 346 | whopq | differs | [] | ["one guy couldn't come in for a week"] | one sub's check sat for a week | cost: What did it cost you? (fixed) | cost k=0: the stranger's grammar: Y1: 'And the payment run slipping and subs calling for their money, how much does that cost you?' says you and they in one sentence; the stranger is you |
| `lien-ray-r2-null` | 1 | 5.68 | 309 | whopq | None | [] | [] | it was late | — |  |
| `lien-ray-r2-null` | 2 | 5.74 | 313 | whopq | None | [] | [] |  | — |  |
| `lien-ray-r2-null` | 3 | 5.78 | 311 | whopq | None | [] | [] | it was late | — |  |
| `lien-ray-thin` | 1 | 2.35 | 313 | whopq | None | [] | [] |  | way: How did you do it that time? (fixed) |  |
| `lien-ray-thin` | 2 | 2.27 | 313 | whopq | None | [] | [] |  | way: How did you do it that time? (fixed) |  |
| `lien-ray-thin` | 3 | 2.26 | 313 | whopq | None | [] | [] |  | way: How did you do it that time? (fixed) |  |
| `lien-sandra-differs-own` | 1 | 3.33 | 367 | whopq | differs | [] | ["portal wouldn't take waiver, insurance cert had lapsed in… | one waiver held two days | cost: What did it cost you? (fixed) | cost k=0: the stranger's grammar: Y1: 'And the payment run slipping with subs calling about their money, how much does that cost you?' says you and they in one sentence; the stranger is you |
| `lien-sandra-differs-own` | 2 | 3.62 | 368 | whopq | differs | [] | ["portal wouldn't take waiver, insurance cert had lapsed in… | one waiver held two days | cost: What did it cost you? (fixed) | cost k=0: the stranger's grammar: Y1: 'And the payment run slipping and subs calling about their money, how much does that cost you?' says you and they in one sentence; the stranger is you |
| `lien-sandra-differs-own` | 3 | 3.21 | 367 | whopq | differs | [] | ["portal wouldn't take waiver, insurance cert had lapsed in… | one waiver held two days | cost: What did it cost you? (fixed) | cost k=0: the stranger's grammar: Y1: 'And the payment run slipping and subs calling about their money, how much does that cost you?' says you and they in one sentence; the stranger is you |
| `pay-p1-same-all` | 1 | 2.97 | 311 | wHopQ | same | [1, 2] | [] | most of Tuesday afternoon ringing manag… | limit: How do you handle errors being hard to find among all the pay differe… |  |
| `pay-p1-same-all` | 2 | 3.12 | 308 | wHopQ | same | [1, 2] | [] | most of Tuesday afternoon ringing manag… | limit: How do you handle finding errors among all the pay differences? |  |
| `pay-p1-same-all` | 3 | 3.19 | 308 | wHopQ | same | [1, 2] | [] | most of Tuesday afternoon ringing manag… | limit: How do you handle finding errors among all the pay differences? |  |
| `pay-p2-differs` | 1 | 3.43 | 374 | whopq | differs | [] | ["one manager hadn't approved his team's timesheets"] | check about forty minutes, waiting on m… | cost: And the payroll run waiting while big differences get worked out, how… |  |
| `pay-p2-differs` | 2 | 3.54 | 372 | whopq | differs | [] | ["one manager hadn't approved his team's timesheets"] | forty minutes checking, waiting on a ma… | cost: And the payroll run waiting while big differences are worked out, how… |  |
| `pay-p2-differs` | 3 | 3.79 | 368 | whopq | differs | [] | ["manager hadn't approved his team's timesheets"] | forty minutes check, waiting on manager… | cost: And the run waiting while big differences get worked out, how much do… |  |
| `pay-p3-same-new-missing` | 1 | 3.39 | 356 | whopq | same | [0] | ['export comes out as a PDF, retyping half of it'] | best part of two days | limit: How do you handle telling whether a pay difference is seasonal or an …; limit: How do you handle changes since the last run that nobody flags?; cost: And the payroll run waiting while big differences are worked out by h… |  |
| `pay-p3-same-new-missing` | 2 | 3.07 | 352 | whopq | same | [0] | ['export comes out as a PDF, retyping half of it'] | best part of two days | limit: How do you handle telling whether a pay difference is seasonal or an …; limit: How do you handle finding what changed since your last run?; cost: And the payroll run waiting on big differences worked out by hand, ho… |  |
| `pay-p3-same-new-missing` | 3 | 2.58 | 311 | whopq | same | [0] | ['export comes out as a PDF, retyping half of it'] | best part of two days | limit: How do you handle telling whether a pay difference is seasonal or an …; limit: How do you handle finding what changed since your last run? |  |
| `pay-p4-thin` | 1 | 3.0 | 315 | whopq | None | [] | [] |  | way: How did you do it that time? (fixed) |  |
| `pay-p4-thin` | 2 | 3.14 | 312 | whopq | None | [] | [] |  | way: How did you do it that time? (fixed) |  |
| `pay-p4-thin` | 3 | 2.89 | 309 | whopq | None | [] | [] |  | way: How did you do it that time? (fixed) |  |
| `rest-dana-missing` | 1 | 3.48 | 366 | whopq | same | [1] | ['produce delivery turned up halfway, had to start walk-in … | had a number by Wednesday, order alread… | limit: How do you handle the count taking your whole evening after close?; limit: How do you handle waste and staff meals not being written down?; cost: And food cost being a guess until the accountant closes the month, ho… |  |
| `rest-dana-missing` | 2 | 3.24 | 370 | whopq | same | [1] | ['produce delivery arrived halfway, had to restart the walk… | had to redo lines; number only Wednesda… | limit: How do you handle the count taking your whole evening after close?; limit: How do you handle waste and staff meals not being written down?; cost: And food cost being a guess until the accountant closes the month, ho… |  |
| `rest-dana-missing` | 3 | 3.58 | 371 | whopq | same | [1] | ['produce delivery arrived halfway, had to restart the walk… | had to restart the count; number came W… | limit: How do you handle the count taking your whole evening after close?; limit: How do you handle waste and staff meals not being written down?; cost: And food cost being a guess until the accountant closes the month, ho… |  |
| `rest-ken-r2-same` | 1 | 3.13 | 338 | whopq | same | [] | [] | took a while | limit: How do you handle the count taking your whole evening after close?; limit: How do you handle invoice prices changing while your sheet keeps old … |  |
| `rest-ken-r2-same` | 2 | 3.41 | 339 | whopq | same | [] | [] | took a while | limit: How do you handle the count taking your whole evening after close?; limit: How do you handle invoice prices changing while your sheet keeps old … |  |
| `rest-ken-r2-same` | 3 | 3.26 | 342 | whopq | same | [] | [] | took a while | limit: How do you handle the count taking your whole evening after close?; limit: How do you handle invoice prices changing while your sheet keeps old … |  |
| `rest-ken-thin` | 1 | 2.33 | 314 | whopq | None | [] | [] |  | way: How did you do it that time? (fixed) |  |
| `rest-ken-thin` | 2 | 2.28 | 312 | whopq | None | [] | [] |  | way: How did you do it that time? (fixed) |  |
| `rest-ken-thin` | 3 | 2.24 | 311 | whopq | None | [] | [] |  | way: How did you do it that time? (fixed) |  |
| `rest-luis-same-all` | 1 | 2.53 | 314 | wHopQ | same | [1, 2] | [] | won't know food cost till the bookkeepe… | limit: How do you handle the count taking your whole evening after close? |  |
| `rest-luis-same-all` | 2 | 2.75 | 314 | wHopQ | same | [1, 2] | [] | won't know food cost till the bookkeepe… | limit: How do you handle the count taking your whole evening after close? |  |
| `rest-luis-same-all` | 3 | 2.63 | 315 | wHopQ | same | [1, 2] | [] | won't know food cost till the bookkeepe… | limit: How do you handle the stock count taking your whole evening after clo… |  |
| `rest-marco-differs-none` | 1 | 2.48 | 364 | whopq | differs | [] | [] |  | wayq: When you let the Sysco rep count and check the P and L later, what ge…; cost: And food cost being a guess until the accountant closes the month, ho… |  |
| `rest-marco-differs-none` | 2 | 2.69 | 364 | whopq | differs | [] | [] |  | wayq: When you let the Sysco rep count and check the P and L later, what ge…; cost: And food cost being a guess until the accountant closes the month, ho… |  |
| `rest-marco-differs-none` | 3 | 2.58 | 364 | whopq | differs | [] | [] |  | wayq: When you let the Sysco rep count and check the P and L later, what ge…; cost: And food cost being a guess until the accountant closes the month, ho… |  |
| `rest-priya-differs-own` | 1 | 2.67 | 368 | whopq | differs | [] | ["app rejected four invoice photos, driver's copy smudged"] | an hour keying invoices in by hand | cost: And food cost being a guess until the accountant closes the month, ho… |  |
| `rest-priya-differs-own` | 2 | 2.66 | 366 | whopq | differs | [] | ["app rejected four invoice photos, driver's copy smudged"] | an hour keying invoices in by hand | cost: And food cost being a guess until the accountant closes the month, ho… |  |
| `rest-priya-differs-own` | 3 | 2.64 | 366 | whopq | differs | [] | ['app rejected four invoice photos because the copy was smu… | an hour keying invoices in by hand | cost: And food cost being a guess until the accountant closes the month, ho… |  |

