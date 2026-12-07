# Spec 182 -- the told scenarios, end to end (20261207T004103Z)

- Profile: `remote` · web https://eval.keeldiscovery.com · project `496cb9a7-529b-4eca-a5c7-89ddd47616c4`
- Founder: `told-182-004104` (Keel's door: aiPath KEEL)
- Credits: 2000 at sign-up -> 0 at the end
- Wall clock: 464 s · eval `412d961`

## The link (served to every stranger)

- PASS -- the story ask: 'Tell me when it was, how you did it, what got in your way, and what it cost you.': served *Think of the most recent time when freight crossed the dock faster than you could measure it. Tell me when it was, how you did it, what got in your way, and what it cost you.*
- PASS -- the Frequency question names what goes wrong: served *How often do you have a shipment go out billed short at the declared size?*

## The six

| # | Scenario | Result | What failed (served vs expected) |
|---|---|---|---|
| 1 | Reinforce | PASS | -- |
| 2 | New limitation | PASS | -- |
| 3 | New cost / pain | FAIL | one more teller on the told card: served 0 vs 1; a new pain row of theirs, count 1, holding their words: served [] vs {"count": 1, "words hold one of": ["credit", "disput", "rebill", "refund", "phone"]} |
| 4 | New way | FAIL | one more teller on the told card: served 2 vs 1 |
| 5 | General answer | PASS | -- |
| 6 | Follow-up | PASS | -- |

### Reinforce (PASS)

- ok -- the response taken (201): served 201
- ok -- counted, not a guess: anchoring ANCHORED: served ANCHORED
- ok -- the boxes read and not guessed: served {"way": "one pallet in ten through dimensioner, rest billed off bill of lading", "wayMatch": "same", "limitsHit": [0, 1, 2], "ownLimits": [], "pain": "billed it short, gave away unpaid trailer space", "painMatch": "same", "guessed": false}
- ok -- one more teller on the told card: served 1
- ok -- the guessed count unchanged: served 0
- ok -- the way read as the founder's (wayMatch same): served one pallet in ten through dimensioner, rest billed off bill of lading
- ok -- the founder's way count rose by 1: served 1
- ok -- hits the founder's limitations (limitsHit not empty): served [0, 1, 2]
- ok -- the same cost: painMatch same and the founder's pain count rose: served {"pain": "billed it short, gave away unpaid trailer space", "painMatch": "same", "count": 1}
- ok -- no new topic, way or pain of theirs: served {"ways": [], "topics": [], "pains": []}

### New limitation (PASS)

- ok -- the response taken (201): served 201
- ok -- counted, not a guess: anchoring ANCHORED: served ANCHORED
- ok -- the boxes read and not guessed: served {"way": "sent a few skids through the frame, billed the rest off paperwork", "wayMatch": "same", "limitsHit": [0, 1], "ownLimits": ["no photo or record of the pallet when it"], "pain": "billed at declared size and ate the difference", "painMatch": "same", "guessed": false}
- ok -- one more teller on the told card: served 1
- ok -- the guessed count unchanged: served 0
- ok -- the way read as the founder's (wayMatch same): served sent a few skids through the frame, billed the rest off paperwork
- ok -- a limitation of their own read, holding their key noun: served ["no photo or record of the pallet when it"]
- ok -- new limitations found: 1 or more, a topic of theirs with their words inside, count 1: served [{"topicId": "8ab2a3a5-37a0-4992-9eef-1f23ec137882", "heading": "No record of the pallet", "count": 1, "phrasings": ["no photo or record of the pallet when it"], "definition": "No photo or record of the pallet is kept as it crosses the dock, so its size can't be shown."}]

### New cost / pain (FAIL)

- ok -- the response taken (201): served 201
- ok -- counted, not a guess: anchoring ANCHORED: served ANCHORED
- ok -- the boxes read and not guessed: served {"way": "measured a sample at the dimensioner, billed the rest by bill of", "wayMatch": "same", "limitsHit": [0, 1], "ownLimits": [], "pain": "hours on the phone, credit issued for whole correction", "painMatch": "differs", "guessed": false}
- FAIL -- one more teller on the told card: served 0 (expected 1)
- ok -- the guessed count unchanged: served 0
- ok -- the way read as the founder's (wayMatch same): served measured a sample at the dimensioner, billed the rest by bill of
- ok -- a pain of their own read (painMatch differs): served {"pain": "hours on the phone, credit issued for whole correction", "painMatch": "differs"}
- FAIL -- a new pain row of theirs, count 1, holding their words: served [] (expected {"count": 1, "words hold one of": ["credit", "disput", "rebill", "refund", "phone"]})

### New way (FAIL)

- ok -- the response taken (201): served 201
- ok -- counted, not a guess: anchoring ANCHORED: served ANCHORED
- ok -- the boxes read and not guessed: served {"way": "cubed at door twelve dimensioner, rest sized by eye, written on label", "wayMatch": "differs", "limitsHit": [0, 2], "ownLimits": [], "pain": "a lot went out sized by eye and billed", "painMatch": "same", "guessed": false}
- FAIL -- one more teller on the told card: served 2 (expected 1)
- ok -- the guessed count unchanged: served 0
- ok -- another way read (wayMatch differs): served {"way": "cubed at door twelve dimensioner, rest sized by eye, written on label", "wayMatch": "differs"}
- ok -- an extra line of theirs under How they do it today, count 1: served [{"label": "cubed at door twelve dimensioner, rest sized by", "count": 1, "words": ["cubed at door twelve dimensioner, rest sized by eye, written on label"]}]
- ok -- the ways panel serves it: a group not the founder's, count 1 of the stories read: served {"state": "GROUPED", "read": 4, "groups": [{"label": "sending a sample of shipments through the dimensioning station, the camera frame down by door one, and billing everything else by the size the shipper wrote on the bill of lading", "count": 3, "founders": true}, {"label": "cubed at door twelve dimensioner, rest sized by", "count": 1, "founders": false}]}
- ok -- still asked Frequency: the answer stored on their record: served [{"dimension": "problem.frequency", "question": "How often do you have a shipment go out billed short at the declared size?", "answer": "Most times"}]
- ok -- the Frequency question names what goes wrong: served How often do you have a shipment go out billed short at the declared size?

### General answer (PASS)

- ok -- the response taken (201): served 201
- ok -- read as a guess: anchoring GUESSED: served GUESSED
- ok -- the told card's guessed rose by 1: served 1
- ok -- set aside from every count: tellers unchanged: served 0
- ok -- no row moved: the founder's way, limitations and pain counts unchanged: served {"way": 3, "pain": 3, "limits": [4, 3, 2]}
- ok -- no new row of theirs (ways, topics, pains): served {"way": [{"label": "cubed at door twelve dimensioner, rest sized by", "count": 1, "words": ["cubed at door twelve dimensioner, rest sized by eye, written on label"]}], "limits": [{"topicId": "8ab2a3a5-37a0-4992-9eef-1f23ec137882", "heading": "No record of the pallet", "count": 1, "phrasings": ["no photo or record of the pallet when it"], "definition": "No photo or record of the pallet is kept as i ...

### Follow-up (PASS)

- ok -- the response taken (201): served 201
- ok -- counted, not a guess: anchoring ANCHORED: served ANCHORED
- ok -- the boxes read and not guessed: served {"way": "a few skids through the frame, rest billed off bill of lading", "wayMatch": "same", "limitsHit": [0, 1, 2], "ownLimits": [], "pain": "oversized stuff went out billed at the declared size", "painMatch": "same", "guessed": false}
- ok -- one more teller on the told card: served 1
- ok -- the guessed count unchanged: served 0
- ok -- the way read as the founder's (wayMatch same): served a few skids through the frame, rest billed off bill of lading
- ok -- the founder's way count rose by 1: served 4
- ok -- Keel asked the Importance follow-up on the wire: served ["problem.importance"]
- ok -- the Importance follow-up recorded with the stranger's words: served [{"dimension": "problem.importance", "question": "You said none of these. What would you most like made easier instead?", "text": "Honestly, getting the shippers to put the right size on the paperwork the first time, so I'm not chasing corrections all week."}]
- ok -- no more than 3 follow-ups asked and recorded: served {"asked": 1, "recorded": 1}


## Read after the run (the snapshots, `snapshots.json`)

The new-pain stranger's boxes were on their record 6.5 s after the answer (ANCHORED, `painMatch` differs, pain *hours on
the phone, credit issued for whole correction*), but the told card had not counted them yet: tellers 2 -> 2, no pain row.
On the next snapshot (after the new-way stranger) the told card held tellers 4 (2 more), the pain row of theirs *hours on
the phone, credit issued for whole* with count 1, and the new way's row -- so scenario 3's two FAILs and scenario 4's one
FAIL (*one more teller: served 2*) are the HARNESS reading too early, not the product. Fixed after the run
(`told_scenarios.settled` waits for the told card to count the stranger, given the snapshot before); not re-run (the
coordinator's one run).

| after | tellers | guessed | pain rows of theirs | way rows of theirs | topics of theirs |
|---|---|---|---|---|---|
| reinforce | 1 | 0 | -- | -- | -- |
| new-limitation | 2 | 0 | -- | -- | No record of the pallet (1) |
| new-pain | 2 | 0 | -- | -- | No record of the pallet (1) |
| new-way | 4 | 0 | hours on the phone, credit issued for whole (1) | cubed at door twelve dimensioner, rest s... (1) | No record of the pallet (1) |
| general | 4 | 1 | (same) | (same) | (same) |
| follow-up | 5 | 1 | (same) | (same) | (same) |
