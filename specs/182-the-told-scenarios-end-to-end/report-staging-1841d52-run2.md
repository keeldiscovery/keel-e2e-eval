# Spec 182 -- the told scenarios, end to end (20261207T005058Z)

- Profile: `remote` · web https://eval.keeldiscovery.com · project `f1817c33-8347-430f-8586-7472d582ea6f`
- Founder: `told-182-005058` (Keel's door: aiPath KEEL)
- Credits: 2000 at sign-up -> 0 at the end
- Wall clock: 416 s · eval `98a8d3c`

## The link (served to every stranger)

- PASS -- the story ask: 'Tell me when it was, how you did it, what got in your way, and what it cost you.': served *Think of the most recent time when freight crossed the dock faster than you could measure it. Tell me when it was, how you did it, what got in your way, and what it cost you.*
- PASS -- the Frequency question names what goes wrong: served *How often do you have a shipment go out billed short at its declared size?*

## The six

| # | Scenario | Result | What failed (served vs expected) |
|---|---|---|---|
| 1 | Reinforce | PASS | -- |
| 2 | New limitation | PASS | -- |
| 3 | New cost / pain | PASS | -- |
| 4 | New way | PASS | -- |
| 5 | General answer | PASS | -- |
| 6 | Follow-up | PASS | -- |

## How long the told card took to count each stranger

Seconds from the answer taken (201) to the told card counting them (one more teller, or one more guess), read every second; and to everything settled (the ways, the topics, Insights).

| Scenario | Counted after (s) | Settled after (s) |
|---|---|---|
| Reinforce | 11.5 | 11.5 |
| New limitation | 8.1 | 10.4 |
| New cost / pain | 9.1 | 9.1 |
| New way | 11.4 | 11.4 |
| General answer | 3.5 | 8.0 |
| Follow-up | 8.0 | 8.0 |

### Reinforce (PASS)

- ok -- the response taken (201): served 201
- ok -- counted, not a guess: anchoring ANCHORED: served ANCHORED
- ok -- the boxes read and not guessed: served {"way": "one pallet in ten through the dimensioner, rest billed off bill of", "wayMatch": "same", "limitsHit": [0, 1, 2], "ownLimits": [], "pain": "billed it short, gave away trailer space never paid", "painMatch": "same", "guessed": false}
- ok -- one more teller on the told card: served 1
- ok -- the guessed count unchanged: served 0
- ok -- the way read as the founder's (wayMatch same): served one pallet in ten through the dimensioner, rest billed off bill of
- ok -- the founder's way count rose by 1: served 1
- ok -- hits the founder's limitations (limitsHit not empty): served [0, 1, 2]
- ok -- the same cost: painMatch same and the founder's pain count rose: served {"pain": "billed it short, gave away trailer space never paid", "painMatch": "same", "count": 1}
- ok -- no new topic, way or pain of theirs: served {"ways": [], "topics": [], "pains": []}

### New limitation (PASS)

- ok -- the response taken (201): served 201
- ok -- counted, not a guess: anchoring ANCHORED: served ANCHORED
- ok -- the boxes read and not guessed: served {"way": "sent a few skids through the frame, billed the rest off paperwork", "wayMatch": "same", "limitsHit": [0, 1], "ownLimits": ["no photo or record of the pallet's size"], "pain": "billed at declared size and ate the difference", "painMatch": "same", "guessed": false}
- ok -- one more teller on the told card: served 1
- ok -- the guessed count unchanged: served 0
- ok -- the way read as the founder's (wayMatch same): served sent a few skids through the frame, billed the rest off paperwork
- ok -- a limitation of their own read, holding their key noun: served ["no photo or record of the pallet's size"]
- ok -- new limitations found: 1 or more, a topic of theirs with their words inside, count 1: served [{"topicId": "ff45cb99-ceaf-4e53-acbd-9182d0790505", "heading": "No record of pallet size", "count": 1, "phrasings": ["no photo or record of the pallet's size"], "definition": "Nothing records a pallet's size as it crosses the dock, so billing cannot match its true size."}]

### New cost / pain (PASS)

- ok -- the response taken (201): served 201
- ok -- counted, not a guess: anchoring ANCHORED: served ANCHORED
- ok -- the boxes read and not guessed: served {"way": "measured a sample at the dimensioner, billed the rest by bill of", "wayMatch": "same", "limitsHit": [0, 1], "ownLimits": [], "pain": "rebilled, disputed, credit issued, hours on the phone", "painMatch": "differs", "guessed": false}
- ok -- one more teller on the told card: served 1
- ok -- the guessed count unchanged: served 0
- ok -- the way read as the founder's (wayMatch same): served measured a sample at the dimensioner, billed the rest by bill of
- ok -- a pain of their own read (painMatch differs): served {"pain": "rebilled, disputed, credit issued, hours on the phone", "painMatch": "differs"}
- ok -- a new pain row of theirs, count 1, holding their words: served [{"label": "rebilled, disputed, credit issued, hours on the phone", "count": 1, "words": ["rebilled, disputed, credit issued, hours on the phone"]}]

### New way (PASS)

- ok -- the response taken (201): served 201
- ok -- counted, not a guess: anchoring ANCHORED: served ANCHORED
- ok -- the boxes read and not guessed: served {"way": "cube near door twelve at the dimensioner, size the rest by eye", "wayMatch": "differs", "limitsHit": [1, 2], "ownLimits": [], "pain": "a lot went out sized by eye and billed", "painMatch": "same", "guessed": false}
- ok -- one more teller on the told card: served 1
- ok -- the guessed count unchanged: served 0
- ok -- another way read (wayMatch differs): served {"way": "cube near door twelve at the dimensioner, size the rest by eye", "wayMatch": "differs"}
- ok -- an extra line of theirs under How they do it today, count 1: served [{"label": "cube near door twelve at the dimensioner, size", "count": 1, "words": ["cube near door twelve at the dimensioner, size the rest by eye"]}]
- ok -- the ways panel serves it: a group not the founder's, count 1 of the stories read: served {"state": "GROUPED", "read": 4, "groups": [{"label": "sending a sample of shipments through the dimensioning station, the camera frame down by door one, and billing everything else by the size the shipper wrote on the bill of lading", "count": 3, "founders": true}, {"label": "cube near door twelve at the dimensioner, size", "count": 1, "founders": false}]}
- ok -- still asked Frequency: the answer stored on their record: served [{"dimension": "problem.frequency", "question": "How often do you have a shipment go out billed short at its declared size?", "answer": "Most times"}]
- ok -- the Frequency question names what goes wrong: served How often do you have a shipment go out billed short at its declared size?

### General answer (PASS)

- ok -- the response taken (201): served 201
- ok -- read as a guess: anchoring GUESSED: served GUESSED
- ok -- the told card's guessed rose by 1: served 1
- ok -- set aside from every count: tellers unchanged: served 0
- ok -- no row moved: the founder's way, limitations and pain counts unchanged: served {"way": 3, "pain": 3, "limits": [3, 4, 2]}
- ok -- no new row of theirs (ways, topics, pains): served {"way": [{"label": "cube near door twelve at the dimensioner, size", "count": 1, "words": ["cube near door twelve at the dimensioner, size the rest by eye"]}], "limits": [{"topicId": "ff45cb99-ceaf-4e53-acbd-9182d0790505", "heading": "No record of pallet size", "count": 1, "phrasings": ["no photo or record of the pallet's size"], "definition": "Nothing records a pallet's size as it crosses the doc ...

### Follow-up (PASS)

- ok -- the response taken (201): served 201
- ok -- counted, not a guess: anchoring ANCHORED: served ANCHORED
- ok -- the boxes read and not guessed: served {"way": "a few skids through the frame, rest billed off the bill of", "wayMatch": "same", "limitsHit": [0, 1, 2], "ownLimits": [], "pain": "oversized stuff went out billed at the declared size", "painMatch": "same", "guessed": false}
- ok -- one more teller on the told card: served 1
- ok -- the guessed count unchanged: served 0
- ok -- the way read as the founder's (wayMatch same): served a few skids through the frame, rest billed off the bill of
- ok -- the founder's way count rose by 1: served 4
- ok -- Keel asked the Importance follow-up on the wire: served ["problem.importance"]
- ok -- the Importance follow-up recorded with the stranger's words: served [{"dimension": "problem.importance", "question": "You said none of these. What would you most like made easier instead?", "text": "Honestly, getting the shippers to put the right size on the paperwork the first time, so I'm not chasing corrections all week."}]
- ok -- no more than 3 follow-ups asked and recorded: served {"asked": 1, "recorded": 1}

