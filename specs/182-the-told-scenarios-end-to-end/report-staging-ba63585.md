# Spec 182 -- the told scenarios, end to end (20261207T045909Z)

- Profile: `remote` · web https://eval.keeldiscovery.com · project `ac3148fe-3ce7-4b94-abdb-7efd0c25adb7`
- Founder: `told-182-045910` (Keel's door: aiPath KEEL)
- Credits: 2000 at sign-up -> 0 at the end
- Wall clock: 416 s · eval `f3b072b`

## The link (served to every stranger)

- PASS -- the story ask: 'Tell me when it was, how you did it, what got in your way, and what it cost you.': served *Think of your last shift. Tell me when it was, how you did it, what got in your way, and what it cost you.*
- PASS -- the story ask's first sentence is grammatical (keel-cloud 336: never 'your last a ...'): served *Think of your last shift. Tell me when it was, how you did it, what got in your way, and what it cost you.*
- PASS -- the Frequency question names what goes wrong: served *How often do you have a shipment go out billed short at its declared size?*

## The six

| # | Scenario | Result | What failed (served vs expected) |
|---|---|---|---|
| 1 | Reinforce | FAIL | no new topic, way or pain of theirs: served {"ways": [], "topics": [{"topicId": "155df29f-7534-4fd0-9f7e-b80f2e5efc4e", "heading": "Backed-up doors skip the frame", "count": 1, "phrasings": ["doors backed up, stopped sending freight to the fram ... vs none |
| 2 | New limitation | PASS | -- |
| 3 | New cost / pain | PASS | -- |
| 4 | New way | PASS | -- |
| 5 | General answer | PASS | -- |
| 6 | Follow-up | PASS | -- |

## How long the told card took to count each stranger

Seconds from the answer taken (201) to the told card counting them (one more teller, or one more guess), read every second; and to everything settled (the ways, the topics, Insights).

| Scenario | Counted after (s) | Settled after (s) |
|---|---|---|
| Reinforce | 7.0 | 9.2 |
| New limitation | 6.9 | 10.4 |
| New cost / pain | 10.3 | 10.3 |
| New way | 9.1 | 9.1 |
| General answer | 4.7 | 9.2 |
| Follow-up | 13.1 | 13.1 |

### Reinforce (FAIL)

- ok -- the response taken (201): served 201
- ok -- counted, not a guess: anchoring ANCHORED: served ANCHORED
- ok -- the boxes read and not guessed: served {"way": "one pallet in ten dimensioned, rest billed off bill of lading", "wayMatch": "same", "limitsHit": [0, 1, 2], "ownLimits": ["doors backed up, stopped sending freight to the frame"], "pain": "billed short, gave away unpaid trailer space", "painMatch": "same", "guessed": false}
- ok -- one more teller on the told card: served 1
- ok -- the guessed count unchanged: served 0
- ok -- the way read as the founder's (wayMatch same): served one pallet in ten dimensioned, rest billed off bill of lading
- ok -- the founder's way count rose by 1: served 1
- ok -- hits the founder's limitations (limitsHit not empty): served [0, 1, 2]
- ok -- the same cost: painMatch same and the founder's pain count rose: served {"pain": "billed short, gave away unpaid trailer space", "painMatch": "same", "count": 1}
- FAIL -- no new topic, way or pain of theirs: served {"ways": [], "topics": [{"topicId": "155df29f-7534-4fd0-9f7e-b80f2e5efc4e", "heading": "Backed-up doors skip the frame", "count": 1, "phrasings": ["doors backed up, stopped sending freight to the frame"], "definition": "When doors back up, freight stops going to the frame, so it goes unmeasured and unbilled at true size."}], "pains": []} (expected none)

### New limitation (PASS)

- ok -- the response taken (201): served 201
- ok -- counted, not a guess: anchoring ANCHORED: served ANCHORED
- ok -- the boxes read and not guessed: served {"way": "sent a few skids through the frame, billed the rest off paperwork", "wayMatch": "same", "limitsHit": [0, 1], "ownLimits": ["no photo or record of the pallet"], "pain": "billed at declared size and ate the difference", "painMatch": "same", "guessed": false}
- ok -- one more teller on the told card: served 1
- ok -- the guessed count unchanged: served 0
- ok -- the way read as the founder's (wayMatch same): served sent a few skids through the frame, billed the rest off paperwork
- ok -- a limitation of their own read, holding their key noun: served ["no photo or record of the pallet"]
- ok -- new limitations found: 1 or more, a topic of theirs with their words inside, count 1: served [{"topicId": "c19c8492-92f7-4b6b-8594-e3eccfb9b747", "heading": "No photo or record of pallet", "count": 1, "phrasings": ["no photo or record of the pallet"], "definition": "Nothing records the pallet as it crossed, so its true size cannot be shown later."}]

### New cost / pain (PASS)

- ok -- the response taken (201): served 201
- ok -- counted, not a guess: anchoring ANCHORED: served ANCHORED
- ok -- the boxes read and not guessed: served {"way": "measured a sample at the dimensioner, billed the rest by bill of", "wayMatch": "same", "limitsHit": [0, 1, 4], "ownLimits": [], "pain": "hours on the phone, then a credit for the", "painMatch": "differs", "guessed": false}
- ok -- one more teller on the told card: served 1
- ok -- the guessed count unchanged: served 0
- ok -- the way read as the founder's (wayMatch same): served measured a sample at the dimensioner, billed the rest by bill of
- ok -- a pain of their own read (painMatch differs): served {"pain": "hours on the phone, then a credit for the", "painMatch": "differs"}
- ok -- a new pain row of theirs, count 1, holding their words: served [{"label": "hours on the phone, then a credit for", "count": 1, "words": ["hours on the phone, then a credit for the"]}]

### New way (PASS)

- ok -- the response taken (201): served 201
- ok -- counted, not a guess: anchoring ANCHORED: served ANCHORED
- ok -- the boxes read and not guessed: served {"way": "cube near door twelve dimensioner, everything else sized by eye, written on", "wayMatch": "differs", "limitsHit": [0, 3], "ownLimits": [], "pain": "a lot went out sized by eye and billed", "painMatch": "same", "guessed": false}
- ok -- one more teller on the told card: served 1
- ok -- the guessed count unchanged: served 0
- ok -- another way read (wayMatch differs): served {"way": "cube near door twelve dimensioner, everything else sized by eye, written on", "wayMatch": "differs"}
- ok -- an extra line of theirs under How they do it today, count 1: served [{"label": "cube near door twelve dimensioner, everything else sized", "count": 1, "words": ["cube near door twelve dimensioner, everything else sized by eye, written on"]}]
- ok -- the ways panel serves it: a group not the founder's, count 1 of the stories read: served {"state": "GROUPED", "read": 4, "groups": [{"label": "sending a sample of shipments through the dimensioning station, the camera frame down by door one, and billing everything else by the size the shipper wrote on the bill of lading", "count": 3, "founders": true}, {"label": "cube near door twelve dimensioner, everything else sized", "count": 1, "founders": false}]}
- ok -- still asked Frequency: the answer stored on their record: served [{"dimension": "problem.frequency", "question": "How often do you have a shipment go out billed short at its declared size?", "answer": "Most times"}]
- ok -- the Frequency question names what goes wrong: served How often do you have a shipment go out billed short at its declared size?

### General answer (PASS)

- ok -- the response taken (201): served 201
- ok -- read as a guess: anchoring GUESSED: served GUESSED
- ok -- the told card's guessed rose by 1: served 1
- ok -- set aside from every count: tellers unchanged: served 0
- ok -- no row moved: the founder's way, limitations and pain counts unchanged: served {"way": 3, "pain": 3, "limits": [4, 3, 1]}
- ok -- no new row of theirs (ways, topics, pains): served {"way": [{"label": "cube near door twelve dimensioner, everything else sized", "count": 1, "words": ["cube near door twelve dimensioner, everything else sized by eye, written on"]}], "limits": [{"topicId": "155df29f-7534-4fd0-9f7e-b80f2e5efc4e", "heading": "Backed-up doors skip the frame", "count": 2, "phrasings": ["doors backed up, stopped sending freight to the frame", "far doors got slammed and ...

### Follow-up (PASS)

- ok -- the response taken (201): served 201
- ok -- counted, not a guess: anchoring ANCHORED: served ANCHORED
- ok -- the boxes read and not guessed: served {"way": "a few skids through the frame, rest billed off bill of lading", "wayMatch": "same", "limitsHit": [0, 1, 2, 3], "ownLimits": [], "pain": "oversized stuff went out billed at the declared size", "painMatch": "same", "guessed": false}
- ok -- one more teller on the told card: served 1
- ok -- the guessed count unchanged: served 0
- ok -- the way read as the founder's (wayMatch same): served a few skids through the frame, rest billed off bill of lading
- ok -- the founder's way count rose by 1: served 4
- ok -- Keel asked the Importance follow-up on the wire: served ["problem.importance"]
- ok -- the Importance follow-up recorded with the stranger's words: served [{"dimension": "problem.importance", "question": "You said none of these. What would you most like made easier instead?", "text": "Honestly, getting the shippers to put the right size on the paperwork the first time, so I'm not chasing corrections all week."}]
- ok -- no more than 3 follow-ups asked and recorded: served {"asked": 1, "recorded": 1}


# Spec 182 -- the Insights topics (keel-cloud 334)

## After the six (read 0.1 s after the last answer; still grouping: none)

- **problem.frequency** -- status `HOLDING_UP`, state `GROUPED`, 1 topic(s)
  - *Slow nights let more go through the frame* -- On a slow night more can be sent through the frame, so less goes out on the paperwork. (1 of 5, WORDS)
    - Teresa Okafor [AGAINST, Now and then]: "On a slow night we can send more through the frame, so less goes out on the paperwork."
    - judged: holds every rule
- **problem.importance** -- status `HOLDING_UP`, state `GROUPED`, 1 topic(s)
  - *Shippers put the wrong size on paperwork* -- Shippers do not put the right size on the paperwork the first time, so corrections have to be chased all week. (1 of 5, WORDS)
    - Angela Moretti [AGAINST, None of these]: "Honestly, getting the shippers to put the right size on the paperwork the first time, so I'm not chasing corrections all week."
    - judged: holds every rule

## The join stranger (PASS; response 201, whys ['problem.importance'], Insights read 3.1 s after)

- ok -- their words are in a topic: [{'name': 'Shippers put the wrong size on paperwork', 'what': 'Shippers do not put the right size on the paperwork the first time, so corrections have to be chased all week.', 'count': 2, 'of': 6, 'source': 'WORDS', 'people': [{'name': 'Angela Moretti', 'text': "Honestly, getting the shippers to put the right size on the paperwork the first time, so I'm not chasing corrections all week.", 'option': 'None of these', 'side': 'AGAINST'}, {'name': 'Luis Ortega', 'text': "Getting the shippers to write the real size on the bill of lading in the first place, so we're not stuck chasing corrections.", 'option': 'None of these', 'side': 'AGAINST'}]}]
- ok -- JOINED an existing topic: the same name and sentence: {'holding': [('Shippers put the wrong size on paperwork', 'Shippers do not put the right size on the paperwork the first time, so corrections have to be chased all week.')], 'existing': [('Shippers put the wrong size on paperwork', 'Shippers do not put the right size on the paperwork the first time, so corrections have to be chased all week.')]}
- ok -- its count rose by 1: [('Shippers put the wrong size on paperwork', 1, 2)]
- ok -- no topic added: ['Shippers put the wrong size on paperwork']

Importance after:
- **problem.importance** -- status `HOLDING_UP`, state `GROUPED`, 1 topic(s)
  - *Shippers put the wrong size on paperwork* -- Shippers do not put the right size on the paperwork the first time, so corrections have to be chased all week. (2 of 6, WORDS)
    - Angela Moretti [AGAINST, None of these]: "Honestly, getting the shippers to put the right size on the paperwork the first time, so I'm not chasing corrections all week."
    - Luis Ortega [AGAINST, None of these]: "Getting the shippers to write the real size on the bill of lading in the first place, so we're not stuck chasing corrections."
    - judged: holds every rule

## The new stranger (PASS; response 201, whys ['problem.importance'], Insights read 0.0 s after)

- ok -- their words are in a topic: [{'name': 'Empty trailers not spotted at the right doors', 'what': 'The yard driver does not spot empty trailers at the right doors before the shift starts, so they are hunted for all night.', 'count': 1, 'of': 7, 'source': 'WORDS', 'people': [{'name': 'Priya Natarajan', 'text': 'Getting the yard driver to spot the empty trailers at the right doors before the shift starts, instead of hunting for them all night.', 'option': 'None of these', 'side': 'AGAINST'}]}]
- ok -- a NEW topic, count 1: [('Empty trailers not spotted at the right doors', 'The yard driver does not spot empty trailers at the right doors before the shift starts, so they are hunted for all night.', 1)]
- ok -- every earlier topic kept its exact name and sentence: []

Importance after:
- **problem.importance** -- status `PEOPLE_DISAGREE`, state `GROUPED`, 2 topic(s)
  - *Shippers put the wrong size on paperwork* -- Shippers do not put the right size on the paperwork the first time, so corrections have to be chased all week. (2 of 7, WORDS)
    - Angela Moretti [AGAINST, None of these]: "Honestly, getting the shippers to put the right size on the paperwork the first time, so I'm not chasing corrections all week."
    - Luis Ortega [AGAINST, None of these]: "Getting the shippers to write the real size on the bill of lading in the first place, so we're not stuck chasing corrections."
    - judged: holds every rule
  - *Empty trailers not spotted at the right doors* -- The yard driver does not spot empty trailers at the right doors before the shift starts, so they are hunted for all night. (1 of 7, WORDS)
    - Priya Natarajan [AGAINST, None of these]: "Getting the yard driver to spot the empty trailers at the right doors before the shift starts, instead of hunting for them all night."
    - judged: holds every rule

## Read after the run (00:0x ET)

The Reinforce FAIL is the founder's board, not the stranger's reading: the founder's beat 4 said four limitations (*Only a
sample gets measured ...*, *The billing goes off the size on the paperwork ...*, *Getting a pallet to the station means a
forklift hauling it across the dock and back*, *and on a busy night the crew stops sending freight to the station at
all*) and this build's board kept THREE (`story.json` `limits`): the fourth was dropped. The reinforcer then said it
(*by nine we just stopped sending freight to the frame*) and it was read, truly against that board, as a limitation of
his own (`ownLimits`), a new topic *Backed-up doors skip the frame*. Runs 2-6 kept it (Reinforce PASS). A product
finding on the founder's limitations reading (STORY_TURN / topics), recorded; not re-run (the one re-run was spent on
the Insights settle fault of run 6).
