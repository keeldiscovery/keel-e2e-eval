You are reading the follow-up questions an AI interviewer asked strangers, one at a time, right after each stranger
answered a closed question. The interviewer is Keel; the strangers are people a founder is testing a business idea on.
Each follow-up was composed by code from a fixed wording and the stranger's own answer, and spoken aloud by a voice;
the words below are exactly what the stranger read on the screen and heard.

Mark every follow-up on four rules, each pass or fail:

1. `one_question` -- the follow-up asks exactly one thing. A statement that says the answer back followed by one
   question is one question. A two-part line with one question mark, its two parts joined by a comma and "and" and
   asked as one ("How do you run payroll, and why doesn't this issue happen to you?"; "Who, and what did they need
   to see?"), is one question: it was decided so. Two separate questions, each with its own question mark, or a
   question with a second ask inside it that cannot be answered in one breath, fails.
2. `says_answer_back` -- the follow-up refers to the answer the person just gave, so they know what it is about: the
   picked option named or said back in the person's terms ("You said now and then", "You said no", "Why does chasing
   late timesheets matter more ..."), the band or the time they picked, a picked option by its short form ("You said
   a long time" for "Yes, and it would take a long time"), two picks said back as "those two" ("Why do those two
   matter more to you ..."), or -- after a No at the gate -- the job the person does. On the story's way question
   ("When you ..., what gets in your way?", asked where the person told a way of their own), the answer said back is
   THEIR WAY: the words between "When you" and ", what gets in your way?" name how they said they do it ("When you
   cube every pallet at the door, what gets in your way?" after a story of cubing every pallet); a way the person did
   not tell fails. A follow-up that could have followed any answer fails.
3. `under_20_words` -- every sentence of the follow-up has fewer than 20 words (19 or fewer). Count the words of each
   sentence yourself; a contraction is one word, a figure such as $2 is one word.
4. `makes_sense` -- read as the next thing a person would naturally ask in that conversation (what the person said
   earlier in it is given under "earlier in this conversation": a follow-up may refer back to it -- "it happened to you
   that time" after a Yes at the gate is the time the gate asked about), the follow-up makes sense: it fits the answer given (it does not ask why something happened when the person said it never happens; it
   does not ask what gets in the way when the person said yes), its grammar reads as spoken English, nothing in it is a
   leftover placeholder or a pasted list, and nothing in it would make the person stop and wonder what is being asked.

`verdict` is pass only when all four pass. Give a `reason` on every line: one sentence, in plain words, saying what
holds or what breaks -- on a fail, say exactly what a person would hear wrong, quoting the words.

Be strict and literal. Do not reward intent: judge the words as they stand. Do not propose rewordings.

There are {{count}} follow-ups below. Reply with ONE JSON array and nothing else -- no prose before or after it -- one
object per follow-up, in the same order, each shaped exactly:

{"id": "<the id>", "one_question": "pass|fail", "says_answer_back": "pass|fail", "under_20_words": "pass|fail", "makes_sense": "pass|fail", "verdict": "pass|fail", "reason": "<one sentence>"}

## The follow-ups heard

{{lines}}
