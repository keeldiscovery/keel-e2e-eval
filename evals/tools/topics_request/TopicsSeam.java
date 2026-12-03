package com.keeldiscovery.cloud.application;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.keeldiscovery.cloud.application.story.SlotFrames;
import com.keeldiscovery.cloud.application.story.StoryChecks;
import com.keeldiscovery.cloud.application.story.StoryContracts;
import com.keeldiscovery.cloud.application.story.StoryReadings.Kind;
import com.keeldiscovery.cloud.application.story.StoryTopics;
import com.keeldiscovery.cloud.domain.project.ExperienceTold;
import com.keeldiscovery.cloud.domain.story.Story;
import com.keeldiscovery.cloud.domain.story.StoryTurns;
import com.keeldiscovery.cloud.domain.vectors.RecallWindow;
import com.keeldiscovery.cloud.domain.vectors.SpokenCap;
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.Instant;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/**
 * keel-e2e-eval spec 181 (FR-2): the seam the topics back-test reaches keel-cloud through -- keel-cloud's OWN classes at
 * the sibling's sha, never a copy. Compiled by {@code evals/topics.py} against the sibling's {@code
 * build/classes/java/main} into the run's own work folder (never into the cloud), and placed in the cloud's {@code
 * application} package only so the package-private statics {@code StoryService.readTurn} decides with ({@code
 * REQUIRED}, {@code personInTheMoment}, {@code longOfferName}, {@code wayAsked}, {@code momentAsked}) and {@code
 * ExperienceReading.boardView} are called as they are, not re-typed. Never part of the cloud.
 *
 * <p>One JSON object a line on stdin ({@code {op, ...}}), one JSON object a line on stdout ({@code {ok, value}} or
 * {@code {ok: false, error}}). The first argument is the sibling's {@code inference-instructions} folder. What each
 * op mirrors is named on it; where the cloud builds a map inline (the payload, the beat's context, the read's context)
 * it is built here line for line, its source named.
 */
public final class TopicsSeam {

    private static final ObjectMapper OM = new ObjectMapper();
    private static Path instructions;

    private TopicsSeam() {
    }

    public static void main(String[] args) throws Exception {
        instructions = Path.of(args[0]);
        PrintStream out = new PrintStream(System.out, true, StandardCharsets.UTF_8);
        BufferedReader in = new BufferedReader(new InputStreamReader(System.in, StandardCharsets.UTF_8));
        String line;
        while ((line = in.readLine()) != null) {
            if (line.isBlank()) {
                continue;
            }
            Map<String, Object> answer = new LinkedHashMap<>();
            try {
                @SuppressWarnings("unchecked")
                Map<String, Object> ask = OM.readValue(line, LinkedHashMap.class);
                answer.put("ok", true);
                answer.put("value", op(ask));
            } catch (Throwable e) {
                answer.put("ok", false);
                StringBuilder why = new StringBuilder(e.getClass().getSimpleName() + ": " + e.getMessage());
                for (Throwable cause = e.getCause(); cause != null && cause != cause.getCause(); cause = cause.getCause()) {
                    why.append(" <- ").append(cause.getClass().getSimpleName()).append(": ").append(cause.getMessage());
                }
                answer.put("error", why.toString());
            }
            out.println(OM.writeValueAsString(answer));
        }
    }

    @SuppressWarnings("unchecked")
    static Object op(Map<String, Object> ask) throws Exception {
        String op = (String) ask.get("op");
        Map<String, Object> c = ask.get("case") instanceof Map<?, ?> m ? (Map<String, Object>) m : Map.of();
        return switch (op) {
            case "request" -> request(Kind.valueOf((String) ask.get("kind")), (Map<String, Object>) ask.get("context"),
                    (String) ask.get("repair"));
            case "instruction" -> instruction(Kind.valueOf((String) ask.get("kind")));
            case "turn_context" -> turnContext(c, (String) ask.get("words"));
            case "turn_verdict" -> turnVerdict((Map<String, Object>) ask.get("context"),
                    (Map<String, Object>) ask.get("result"), ((Number) ask.get("attempt")).intValue());
            case "clause_faults" -> StoryChecks.clauseFaults(strings(ask.get("limits")), strings(ask.get("agreed")));
            case "topics_context" -> StoryTopics.context(slots(c, false));
            case "topics_check" -> StoryTopics.check((Map<String, Object>) ask.get("result"),
                    ((Number) ask.get("limits")).intValue());
            case "topics_read" -> topicsRead((Map<String, Object>) ask.get("result"));
            case "topics_fallback" -> topicsOf(StoryTopics.fallback(strings(ask.get("limits"))));
            case "excerpt_faults" -> StoryTopics.excerptFaults((String) ask.get("excerpt"));
            case "read_context" -> readContext(c, (String) ask.get("text"));
            case "read_check" -> ExperienceReading.check((Map<String, Object>) ask.get("result"), board(c));
            case "code_atoms" -> atoms(ExperienceCoding.atoms(first(c, (Map<String, Object>) ask.get("result"))));
            case "code_context" -> ExperienceCoding.context(board(c), atomsOf(ask.get("atoms")));
            case "code_check" -> ExperienceCoding.check((Map<String, Object>) ask.get("result"),
                    atomsOf(ask.get("atoms")), board(c).limits().size());
            case "code_differing" -> differing(c, (Map<String, Object>) ask.get("result"),
                    (Map<String, Object>) ask.get("second"));
            case "code_settle" -> settle(c, (Map<String, Object>) ask.get("result"),
                    (Map<String, Object>) ask.get("second"), (Map<String, Object>) ask.get("third"));
            default -> throw new IllegalArgumentException("no op " + op);
        };
    }

    // ------------------------------------------------------------------------------------------------ the request

    static String instruction(Kind kind) throws Exception {
        return Files.readString(instructions.resolve(kind.stem() + ".md"));
    }

    /**
     * The request as {@code StoryReader.read} sends it: {@code payload} built as {@code StoryReader.payload} builds it
     * (the context with {@code repair} put last where there is one, no history, an empty input, the kind's contract),
     * {@code ExecutorPrompt.SYSTEM_PROMPT}, {@code ExecutorPrompt.render}, {@code EnvelopeSchema.of(contract)} as the
     * tool's schema, the charge row's {@code maxTokens} and timeout.
     */
    static Map<String, Object> request(Kind kind, Map<String, Object> context, String repair) throws Exception {
        Map<String, Object> contract = StoryContracts.contract(kind);
        Map<String, Object> withRepair = new LinkedHashMap<>(context);
        if (repair != null) {
            withRepair.put("repair", repair);
        }
        Map<String, Object> payload = new LinkedHashMap<>();
        payload.put("instruction", instruction(kind));
        payload.put("context", withRepair);
        payload.put("interaction_history", List.of());
        payload.put("input", Map.of("content", ""));
        payload.put("response_contract", contract);
        Map<String, Object> request = new LinkedHashMap<>();
        request.put("system", ExecutorPrompt.SYSTEM_PROMPT);
        request.put("prompt", ExecutorPrompt.render(payload));
        request.put("envelope", EnvelopeSchema.of(contract));
        request.put("max_tokens", kind.charge().maxTokens());
        request.put("timeout_s", kind.charge().timeout().toSeconds());
        request.put("charge", kind.charge().name());
        return request;
    }

    // ------------------------------------------------------------------------------------------ the atoms leg (beat 3)

    /**
     * Beat 3's context as {@code StoryService.turn(project, 3, words, false, false)} builds it on a story whose beats 1
     * and 2 were answered (the people, the job and the moment read), nothing asked: {@code turn}, {@code question},
     * {@code words}, {@code earlier} null, {@code ask_allowed} true, {@code correction} false, {@code story} ({@code
     * StoryService.slotsView}), {@code draft_statement} true (beat 3 on), {@code draft_cost} ({@code
     * StoryService.draftsTheCost}: false before beat 4).
     */
    static Map<String, Object> turnContext(Map<String, Object> c, String words) {
        Story.Slots slots = slots(c, true);
        Map<Integer, Story.Turn> turns = new HashMap<>();
        turns.put(StoryTurns.WHO, new Story.Turn(String.valueOf(person(c).get("actor_plural")), null, Instant.EPOCH));
        turns.put(StoryTurns.JOB_AND_WHEN, new Story.Turn(String.valueOf(person(c).get("job")), null, Instant.EPOCH));
        Story story = new Story(turns, List.of(), slots, null, null);
        int n = StoryTurns.LIMITS;
        Map<String, Object> context = new LinkedHashMap<>();
        context.put("turn", n);
        context.put("question", StoryTurns.question(n));
        context.put("words", words);
        context.put("earlier", null);
        context.put("ask_allowed", true);
        context.put("correction", false);
        context.put("story", StoryService.slotsView(story.slots()));
        context.put("draft_statement", n >= StoryTurns.LIMITS);
        context.put("draft_cost", StoryService.draftsTheCost(story, n));
        return context;
    }

    /**
     * One pass of {@code StoryService.readTurn}'s loop on {@code result} (attempt 1 or 2): returned at once (off topic,
     * or an ask that is neither the way's nor the moment's); else the slots missing, the moment naming the people, the
     * offer's name over W8, the frames, and spec 307's clause faults (beat 3's rows, the list handed in aside) -- {@code
     * done} where nothing is owed or this is the second attempt, else {@code repair} the line the cloud sends.
     */
    @SuppressWarnings("unchecked")
    static Map<String, Object> turnVerdict(Map<String, Object> context, Map<String, Object> result, int attempt) {
        int n = ((Number) context.get("turn")).intValue();
        boolean draftStatement = Boolean.TRUE.equals(context.get("draft_statement"));
        boolean correcting = Boolean.TRUE.equals(context.get("correction"));
        Map<String, Object> out = new LinkedHashMap<>();
        if (Boolean.TRUE.equals(result.get("off_topic"))
                || StoryService.text(result.get("ask")) != null && Boolean.TRUE.equals(context.get("ask_allowed"))
                && !StoryService.wayAsked(n, result) && !StoryService.momentAsked(n, result)) {
            out.put("returned", true);
            out.put("done", true);
            return out;
        }
        List<String> missing = new ArrayList<>();
        for (String slot : correcting ? List.<String>of() : StoryService.REQUIRED.get(n)) {
            if (absent(result.get(slot))) {
                missing.add(slot);
            }
        }
        if (draftStatement) {
            for (String slot : List.of("statement", "offer_name")) {
                if (absent(result.get(slot)) && !(correcting && context.get("story") instanceof Map<?, ?> told
                        && StoryService.text(told.get(slot)) != null)) {
                    missing.add(slot);
                }
            }
        }
        String person = StoryService.personInTheMoment(context, result);
        String longName = draftStatement ? StoryService.longOfferName(result) : null;
        List<String> framing = SlotFrames.faults(result, context.get("story") instanceof Map<?, ?> told
                ? (Map<String, Object>) told : Map.of());
        List<String> clauses = n == StoryTurns.LIMITS ? StoryChecks.clauseFaults(strings(result.get("limits")),
                context.get("story") instanceof Map<?, ?> told ? strings(told.get("limits")) : List.of())
                : List.of();
        out.put("returned", false);
        out.put("missing", missing);
        out.put("person", person);
        out.put("long_name", longName);
        out.put("framing", framing);
        out.put("clauses", clauses);
        boolean clean = person == null && longName == null && framing.isEmpty() && clauses.isEmpty();
        if (missing.isEmpty() && (clean || attempt == 2)) {
            out.put("done", true);
            return out;
        }
        out.put("done", false);
        if (attempt == 2) {
            out.put("refused", true);   // the cloud refuses the founder: "Keel could not read that just now."
            return out;
        }
        List<String> reasons = new ArrayList<>();
        if (!missing.isEmpty()) {
            reasons.add("the answer has no " + String.join(", ", missing) + " for beat " + n);
        }
        if (person != null) {
            reasons.add("the circumstance names the people it happens to ('" + person + "'): write the moment from "
                    + "their side -- what reaches them, never them sending what they receive -- and never name them "
                    + "in it");
        }
        if (longName != null) {
            reasons.add(longName);
        }
        reasons.addAll(framing);
        reasons.addAll(clauses);
        out.put("repair", "REFUSED: " + String.join("; ", reasons) + ". Answer again with every slot of the beat.");
        return out;
    }

    /** {@code StoryService.absent} (private there): null, a blank string, an empty list. */
    static boolean absent(Object value) {
        return value == null || value instanceof String text && text.isBlank()
                || value instanceof List<?> list && list.isEmpty();
    }

    // ------------------------------------------------------------------------------------------------ the topics leg

    static Map<String, Object> topicsRead(Map<String, Object> result) {
        StoryTopics.Read read = StoryTopics.read(result);
        Map<String, Object> out = new LinkedHashMap<>();
        out.put("topics", topicsOf(read.topics()));
        out.put("moved", read.moved());
        return out;
    }

    static List<Map<String, Object>> topicsOf(List<Story.Topic> topics) {
        List<Map<String, Object>> out = new ArrayList<>();
        for (Story.Topic t : topics) {
            Map<String, Object> one = new LinkedHashMap<>();
            one.put("heading", t.heading());
            one.put("definition", t.definition());
            one.put("excerpt", t.excerpt());
            one.put("rows", t.rows());
            out.add(one);
        }
        return out;
    }

    // ------------------------------------------------------------------------------------------------- the match leg

    /**
     * The read's context as {@code ExperienceReading.context(project, invitation, board, followUps)} builds it for a
     * yes-sayer's story on the founder's return (no follow-ups asked yet): {@code story} {prompt, text} -- the prompt
     * {@code ScreenContextBuilder.storyPrompt}'s, {@code SpokenCap.storyPrompt(window, circumstance, occasion)} on a
     * corridor with no occasion stem -- {@code person} (the board's, on a board of topics), {@code board} ({@code
     * ExperienceReading.boardView} of {@code ExperienceReading.board(story)}), {@code follow_ups} [] and {@code answers}
     * (the gate answered Yes: {@code StoryGate.wording(window)}).
     */
    static Map<String, Object> readContext(Map<String, Object> c, String text) {
        ExperienceTold.Board board = board(c);
        RecallWindow window = window(c);
        Map<String, Object> story = new LinkedHashMap<>();
        story.put("prompt", SpokenCap.storyPrompt(window, (String) person(c).get("circumstance"),
                (String) person(c).get("occasion")));
        story.put("text", text);
        Map<String, Object> context = new LinkedHashMap<>();
        context.put("story", story);
        if (board != null && board.person() != null) {
            context.put("person", board.person());
        }
        context.put("board", ExperienceReading.boardView(board));
        context.put("follow_ups", List.of());
        Map<String, Object> gate = new LinkedHashMap<>();
        gate.put("question", StoryGate.wording(window));
        gate.put("answer", "Yes");
        context.put("answers", List.of(gate));
        return context;
    }

    /** The board as {@code ExperienceReading.board(story)} makes it from the case's confirmed story (with topics). */
    static ExperienceTold.Board board(Map<String, Object> c) {
        Story story = new Story(Map.of(), List.of(), slots(c, false), Instant.EPOCH, null);
        return ExperienceReading.board(story);
    }

    static ExperienceTold.Boxes first(Map<String, Object> c, Map<String, Object> result) {
        return ExperienceReading.boxes(result, board(c), Instant.EPOCH);
    }

    static List<Map<String, Object>> atoms(List<ExperienceCoding.Atom> atoms) {
        List<Map<String, Object>> out = new ArrayList<>();
        for (ExperienceCoding.Atom a : atoms) {
            Map<String, Object> one = new LinkedHashMap<>();
            one.put("n", a.n());
            one.put("words", a.words());
            one.put("first", a.first());
            out.add(one);
        }
        return out;
    }

    @SuppressWarnings("unchecked")
    static List<ExperienceCoding.Atom> atomsOf(Object said) {
        List<ExperienceCoding.Atom> out = new ArrayList<>();
        for (Object one : (List<Object>) said) {
            Map<String, Object> a = (Map<String, Object>) one;
            out.add(new ExperienceCoding.Atom(((Number) a.get("n")).intValue(), (String) a.get("words"),
                    ((Number) a.get("first")).intValue()));
        }
        return out;
    }

    /** {@code ExperienceReadings.code}'s middle: the second coding's votes and the atoms that differ from the read. */
    static Map<String, Object> differing(Map<String, Object> c, Map<String, Object> result,
            Map<String, Object> second) {
        int topics = board(c).limits().size();
        List<ExperienceCoding.Atom> atoms = ExperienceCoding.atoms(first(c, result));
        Map<Integer, Integer> votes = ExperienceCoding.votes(second, topics);
        Map<String, Object> out = new LinkedHashMap<>();
        out.put("votes", stringKeys(votes));
        out.put("differing", atoms(ExperienceCoding.differing(atoms, votes)));
        return out;
    }

    /**
     * {@code ExperienceReadings.code}'s end: {@code ExperienceCoding.settle} over the first read, the second coding's
     * votes and the third's (null where none was had or it was out of shape) -- the coded boxes' {@code limits_hit},
     * {@code hits}, {@code own_limits}, {@code unsure} and the log line's counts.
     */
    static Map<String, Object> settle(Map<String, Object> c, Map<String, Object> result, Map<String, Object> second,
            Map<String, Object> third) {
        int topics = board(c).limits().size();
        ExperienceTold.Boxes read = first(c, result);
        List<ExperienceCoding.Atom> atoms = ExperienceCoding.atoms(read);
        ExperienceCoding.Coded coded = ExperienceCoding.settle(read, atoms, ExperienceCoding.votes(second, topics),
                third == null ? null : ExperienceCoding.votes(third, topics));
        Map<String, Object> out = new LinkedHashMap<>();
        out.put("limits_hit", coded.boxes().limitsHit());
        List<Map<String, Object>> hits = new ArrayList<>();
        for (ExperienceTold.Hit h : coded.boxes().hits()) {
            Map<String, Object> one = new LinkedHashMap<>();
            one.put("k", h.k());
            one.put("words", h.words());
            hits.add(one);
        }
        out.put("hits", hits);
        out.put("own_limits", coded.boxes().ownLimits());
        List<Map<String, Object>> unsure = new ArrayList<>();
        for (ExperienceTold.Unsure u : coded.boxes().unsure()) {
            Map<String, Object> one = new LinkedHashMap<>();
            one.put("words", u.words());
            one.put("topics", u.topics());
            unsure.add(one);
        }
        out.put("unsure", unsure);
        out.put("atoms", coded.atoms());
        out.put("agreed", coded.agreed());
        out.put("third", coded.third());
        out.put("unsure_n", coded.unsure());
        return out;
    }

    static Map<String, Integer> stringKeys(Map<Integer, Integer> votes) {
        Map<String, Integer> out = new LinkedHashMap<>();
        votes.forEach((k, v) -> out.put(String.valueOf(k), v));
        return out;
    }

    // ----------------------------------------------------------------------------------------------------- the case

    @SuppressWarnings("unchecked")
    static Map<String, Object> person(Map<String, Object> c) {
        return c.get("person") instanceof Map<?, ?> m ? (Map<String, Object>) m : Map.of();
    }

    static RecallWindow window(Map<String, Object> c) {
        if (c.get("window") instanceof Map<?, ?> w && w.get("count") instanceof Number n && w.get("unit") != null) {
            return RecallWindow.of(n.intValue(), RecallWindow.Unit.valueOf(String.valueOf(w.get("unit"))));
        }
        return null;
    }

    /**
     * The case's story slots, built with keel-cloud's own record: the people, the job and the moment (beats 1 and 2);
     * with {@code beatsOneTwo} nothing else (the story beat 3 is read on); else the confirmed story -- the way ({@code
     * act}, {@code steps}), the rows ({@code limits}), the costs, the look hint ({@code domain}, {@code titles}) and the
     * topics ({@code [{heading, definition, excerpt, rows}]}, a stable id each).
     */
    @SuppressWarnings("unchecked")
    static Story.Slots slots(Map<String, Object> c, boolean beatsOneTwo) {
        Map<String, Object> p = person(c);
        String actorPlural = (String) p.get("actor_plural");
        if (beatsOneTwo) {
            return new Story.Slots((String) p.get("actor"), actorPlural, List.of(), actorPlural, (String) p.get("job"),
                    (String) p.get("circumstance"), (String) p.get("occasion"), (String) c.get("occasion_stem"), null,
                    null, null, List.of(), null, List.of(), false, null, null, null, false, List.of(), false, List.of(),
                    List.of(), List.of());
        }
        List<Story.Topic> topics = new ArrayList<>();
        if (c.get("topics") instanceof List<?> list) {
            int i = 0;
            for (Object one : list) {
                Map<String, Object> t = (Map<String, Object>) one;
                List<Integer> rows = new ArrayList<>();
                for (Object k : (List<Object>) t.getOrDefault("rows", List.of())) {
                    rows.add(((Number) k).intValue());
                }
                topics.add(new Story.Topic("00000000-0000-4000-8000-" + String.format("%012d", i++),
                        (String) t.get("heading"), (String) t.get("definition"), (String) t.get("excerpt"), rows));
            }
        }
        List<String> costs = strings(c.get("costs"));
        Story.LookHint hint = new Story.LookHint(strings(p.get("titles")), null, (String) p.get("domain"));
        return new Story.Slots((String) p.get("actor"), actorPlural, List.of(), actorPlural, (String) p.get("job"),
                (String) p.get("circumstance"), (String) p.get("occasion"), (String) c.get("occasion_stem"), "", null,
                hint, strings(c.get("steps")), (String) c.get("act"), strings(c.get("limits")), true,
                costs.isEmpty() ? null : costs.get(0), null, null, false, List.of(), false, costs, topics, List.of());
    }

    static List<String> strings(Object value) {
        List<String> out = new ArrayList<>();
        if (value instanceof List<?> list) {
            for (Object one : list) {
                if (one != null) {
                    out.add(String.valueOf(one));
                }
            }
        }
        return out;
    }
}
