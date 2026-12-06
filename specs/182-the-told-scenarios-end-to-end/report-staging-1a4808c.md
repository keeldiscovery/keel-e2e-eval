# Spec 182 -- the told scenarios, end to end (20261206T233710Z)

- Profile: `remote` · web https://eval.keeldiscovery.com · project `54f4abc9-4717-45e2-b940-ea7059f26961`
- Founder: `told-182-233710` (Keel's door: aiPath KEEL)
- Credits: 2000 at sign-up -> 0 at the end
- Wall clock: 442 s · eval `2574ab7`

## The link (served to every stranger)

- PASS -- the story ask: 'Tell me when it was, how you did it, what got in your way, and what it cost you.': served *Think of the most recent time when freight crossed the dock faster than you could measure it. Tell me when it was, how you did it, what got in your way, and what it cost you.*
- FAIL -- the Frequency question names what goes wrong: served *How often does this happen to you?*

## The six

| # | Scenario | Result | What failed (served vs expected) |
|---|---|---|---|
| 1 | Reinforce | FAIL | TimeoutError: APIRequestContext.get: Timeout 20000ms exceeded.
Call log:
  - → GET https://eval.keeldiscovery.com/v2/i/Xqj7s6HZk7BkE4DYXq39IQ/interview
    - user-agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) HeadlessChrome/156.0.8078.4 Safari/537.36
    - accept: */*
    - accept-encoding: gzip,deflate,br
 |
| 2 | New limitation | PASS | -- |
| 3 | New cost / pain | PASS | -- |
| 4 | New way | FAIL | the Frequency question names what goes wrong: served How often does this happen to you? vs How often ...? naming one of ('bill', 'declar', 'paperwork', 'lading', 'undercharg', 'short') ...; faults: ['names no fa ... |
| 5 | General answer | PASS | -- |
| 6 | Follow-up | PASS | -- |

### Reinforce (FAIL)

- ERROR: TimeoutError: APIRequestContext.get: Timeout 20000ms exceeded.
Call log:
  - → GET https://eval.keeldiscovery.com/v2/i/Xqj7s6HZk7BkE4DYXq39IQ/interview
    - user-agent: Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) HeadlessChrome/156.0.8078.4 Safari/537.36
    - accept: */*
    - accept-encoding: gzip,deflate,br


### New limitation (PASS)

- ok -- the response taken (201): served 201
- ok -- counted, not a guess: anchoring ANCHORED: served ANCHORED
- ok -- the boxes read and not guessed: served {"way": "sent a few skids through the frame, billed the rest off paperwork", "wayMatch": "same", "limitsHit": [0, 1], "ownLimits": ["no photo or record of the pallet leaving"], "pain": "billed at declared size and ate the difference", "painMatch": "same", "guessed": false}
- ok -- one more teller on the told card: served 1
- ok -- the guessed count unchanged: served 0
- ok -- the way read as the founder's (wayMatch same): served sent a few skids through the frame, billed the rest off paperwork
- ok -- a limitation of their own read, holding their key noun: served ["no photo or record of the pallet leaving"]
- ok -- new limitations found: 1 or more, a topic of theirs with their words inside, count 1: served [{"topicId": "e2ec22ef-4f82-4d1f-92ba-a4eb778b2e1e", "heading": "No record of pallet leaving", "count": 1, "phrasings": ["no photo or record of the pallet leaving"], "definition": "Nothing shows the pallet's size as it left the dock, so billing cannot be backed up."}]

### New cost / pain (PASS)

- ok -- the response taken (201): served 201
- ok -- counted, not a guess: anchoring ANCHORED: served ANCHORED
- ok -- the boxes read and not guessed: served {"way": "measured a sample at the dimensioner, billed the rest by bill of", "wayMatch": "same", "limitsHit": [0, 1], "ownLimits": [], "pain": "rebilled, disputed, credit issued, hours on the phone", "painMatch": "differs", "guessed": false}
- ok -- one more teller on the told card: served 1
- ok -- the guessed count unchanged: served 0
- ok -- the way read as the founder's (wayMatch same): served measured a sample at the dimensioner, billed the rest by bill of
- ok -- a pain of their own read (painMatch differs): served {"pain": "rebilled, disputed, credit issued, hours on the phone", "painMatch": "differs"}
- ok -- a new pain row of theirs, count 1, holding their words: served [{"label": "rebilled, disputed, credit issued, hours on the phone", "count": 1, "words": ["rebilled, disputed, credit issued, hours on the phone"]}]

### New way (FAIL)

- ok -- the response taken (201): served 201
- ok -- counted, not a guess: anchoring ANCHORED: served ANCHORED
- ok -- the boxes read and not guessed: served {"way": "one dimensioner at door twelve, everything else sized by eye", "wayMatch": "differs", "limitsHit": [0, 2], "ownLimits": ["far doors got slammed"], "pain": "a lot of it went out billed short", "painMatch": "same", "guessed": false}
- ok -- one more teller on the told card: served 1
- ok -- the guessed count unchanged: served 0
- ok -- another way read (wayMatch differs): served {"way": "one dimensioner at door twelve, everything else sized by eye", "wayMatch": "differs"}
- ok -- an extra line of theirs under How they do it today, count 1: served [{"label": "one dimensioner at door twelve, everything else sized", "count": 1, "words": ["one dimensioner at door twelve, everything else sized by eye"]}]
- ok -- the ways panel serves it: a group not the founder's, count 1 of the stories read: served {"state": "GROUPED", "read": 3, "groups": [{"label": "sending a sample of shipments through the dimensioning station, the camera frame down by door one, and billing everything else by the size the shipper wrote on the bill of lading", "count": 2, "founders": true}, {"label": "one dimensioner at door twelve, everything else sized", "count": 1, "founders": false}]}
- ok -- still asked Frequency: the answer stored on their record: served [{"dimension": "problem.frequency", "question": "How often do you have a shipment go out billed short at the declared size?", "answer": "Most times"}]
- FAIL -- the Frequency question names what goes wrong: served How often does this happen to you? (expected How often ...? naming one of ('bill', 'declar', 'paperwork', 'lading', 'undercharg', 'short') ...; faults: ['names no failure (no billing / declared size / paperwork word)'])

### General answer (PASS)

- ok -- the response taken (201): served 201
- ok -- read as a guess: anchoring GUESSED: served GUESSED
- ok -- the told card's guessed rose by 1: served 1
- ok -- set aside from every count: tellers unchanged: served 0
- ok -- no row moved: the founder's way, limitations and pain counts unchanged: served {"way": 2, "pain": 2, "limits": [3, 2, 1]}
- ok -- no new row of theirs (ways, topics, pains): served {"way": [{"label": "one dimensioner at door twelve, everything else sized", "count": 1, "words": ["one dimensioner at door twelve, everything else sized by eye"]}], "limits": [{"topicId": "e2ec22ef-4f82-4d1f-92ba-a4eb778b2e1e", "heading": "No record of pallet leaving", "count": 1, "phrasings": ["no photo or record of the pallet leaving"], "definition": "Nothing shows the pallet's size as it left t ...

### Follow-up (PASS)

- ok -- the response taken (201): served 201
- ok -- counted, not a guess: anchoring ANCHORED: served ANCHORED
- ok -- the boxes read and not guessed: served {"way": "a few skids through the frame, rest billed off bill of lading", "wayMatch": "same", "limitsHit": [0, 2], "ownLimits": [], "pain": "oversized freight went out billed at the declared size", "painMatch": "same", "guessed": false}
- ok -- one more teller on the told card: served 1
- ok -- the guessed count unchanged: served 0
- ok -- the way read as the founder's (wayMatch same): served a few skids through the frame, rest billed off bill of lading
- ok -- the founder's way count rose by 1: served 3
- ok -- Keel asked the Importance follow-up on the wire: served ["problem.importance"]
- ok -- the Importance follow-up recorded with the stranger's words: served [{"dimension": "problem.importance", "question": "You said none of these. What would you most like made easier instead?", "text": "Honestly, getting the shippers to put the right size on the paperwork the first time, so I'm not chasing corrections all week."}]
- ok -- no more than 3 follow-ups asked and recorded: served {"asked": 1, "recorded": 1}


## Scenario 1 completed on the same project after the read fix (18:45-18:46 ET)

### Reinforce (PASS)

- ok -- the response taken (201): served 201
- ok -- counted, not a guess: anchoring ANCHORED: served ANCHORED
- ok -- the boxes read and not guessed: served {"way": "one pallet in ten through the dimensioner, rest billed off bill of", "wayMatch": "same", "limitsHit": [0, 1, 2], "ownLimits": [], "pain": "billed it short, gave away unpaid trailer space", "painMatch": "same", "guessed": false}
- ok -- one more teller on the told card: served 1
- ok -- the guessed count unchanged: served 0
- ok -- the way read as the founder's (wayMatch same): served one pallet in ten through the dimensioner, rest billed off bill of
- ok -- the founder's way count rose by 1: served 4
- ok -- hits the founder's limitations (limitsHit not empty): served [0, 1, 2]
- ok -- the same cost: painMatch same and the founder's pain count rose: served {"pain": "billed it short, gave away unpaid trailer space", "painMatch": "same", "count": 4}
- ok -- no new topic, way or pain of theirs: served {"ways": [], "topics": [], "pains": []}

