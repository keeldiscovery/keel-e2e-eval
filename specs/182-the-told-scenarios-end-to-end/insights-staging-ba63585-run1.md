# Spec 182 -- the Insights topics (keel-cloud 334)

## After the six (read 0.1 s after the last answer; still grouping: none)

- **problem.frequency** -- status `HOLDING_UP`, state `GROUPED`, 1 topic(s)
  - *Slow nights let more go through the frame* -- On a slow night more can be sent through the frame, so less goes out on the paperwork. (1 of 5, WORDS)
    - Teresa Okafor [AGAINST, Now and then]: "On a slow night we can send more through the frame, so less goes out on the paperwork."
    - judged: holds every rule
- **problem.importance** -- status `HOLDING_UP`, state `GROUPED`, 1 topic(s)
  - *Shippers put the wrong size on paperwork* -- Getting shippers to put the right size on the paperwork the first time is more pressing, so there are no corrections to chase all week. (1 of 5, WORDS)
    - Angela Moretti [AGAINST, None of these]: "Honestly, getting the shippers to put the right size on the paperwork the first time, so I'm not chasing corrections all week."
    - judged: holds every rule

## The join stranger (PASS; response 201, whys ['problem.importance'], Insights read 0.0 s after)

- ok -- their words are in a topic: [{'name': 'Shippers put the wrong size on paperwork', 'what': 'Getting shippers to put the right size on the paperwork the first time is more pressing, so there are no corrections to chase all week.', 'count': 2, 'of': 6, 'source': 'WORDS', 'people': [{'name': 'Angela Moretti', 'text': "Honestly, getting the shippers to put the right size on the paperwork the first time, so I'm not chasing corrections all week.", 'option': 'None of these', 'side': 'AGAINST'}, {'name': 'Luis Ortega', 'text': "Getting the shippers to write the real size on the bill of lading in the first place, so we're not stuck chasing corrections.", 'option': 'None of these', 'side': 'AGAINST'}]}]
- ok -- JOINED an existing topic: the same name and sentence: {'holding': [('Shippers put the wrong size on paperwork', 'Getting shippers to put the right size on the paperwork the first time is more pressing, so there are no corrections to chase all week.')], 'existing': [('Shippers put the wrong size on paperwork', 'Getting shippers to put the right size on the paperwork the first time is more pressing, so there are no corrections to chase all week.')]}
- ok -- its count rose by 1: [('Shippers put the wrong size on paperwork', 1, 2)]
- ok -- no topic added: ['Shippers put the wrong size on paperwork']

Importance after:
- **problem.importance** -- status `HOLDING_UP`, state `GROUPED`, 1 topic(s)
  - *Shippers put the wrong size on paperwork* -- Getting shippers to put the right size on the paperwork the first time is more pressing, so there are no corrections to chase all week. (2 of 6, WORDS)
    - Angela Moretti [AGAINST, None of these]: "Honestly, getting the shippers to put the right size on the paperwork the first time, so I'm not chasing corrections all week."
    - Luis Ortega [AGAINST, None of these]: "Getting the shippers to write the real size on the bill of lading in the first place, so we're not stuck chasing corrections."
    - judged: holds every rule

## The new stranger (FAIL; response 201, whys ['problem.importance'], Insights read 0.0 s after)

- FAIL -- their words are in a topic: []
- FAIL -- a NEW topic, count 1: []
- ok -- every earlier topic kept its exact name and sentence: []

Importance after:
- **problem.importance** -- status `PEOPLE_DISAGREE`, state `GROUPED`, 1 topic(s)
  - *Shippers put the wrong size on paperwork* -- Getting shippers to put the right size on the paperwork the first time is more pressing, so there are no corrections to chase all week. (2 of 7, WORDS)
    - Angela Moretti [AGAINST, None of these]: "Honestly, getting the shippers to put the right size on the paperwork the first time, so I'm not chasing corrections all week."
    - Luis Ortega [AGAINST, None of these]: "Getting the shippers to write the real size on the bill of lading in the first place, so we're not stuck chasing corrections."
    - judged: holds every rule
