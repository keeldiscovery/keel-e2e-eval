package com.keeldiscovery.cloud.application;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.keeldiscovery.cloud.application.interviewer.KeptAnswers;
import com.keeldiscovery.cloud.application.interviewer.PassageComposer;
import com.keeldiscovery.cloud.application.story.StoryContracts;
import com.keeldiscovery.cloud.application.story.StoryReadings.Kind;
import com.keeldiscovery.cloud.domain.connect.InferenceCharge;
import com.keeldiscovery.cloud.domain.connect.InferenceScreen;
import com.keeldiscovery.cloud.domain.project.ExperienceTold;
import com.keeldiscovery.cloud.domain.vectors.SpokenCap;
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.io.PrintStream;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/**
 * keel-e2e-eval spec 183 (FR-3, FR-4): the seam the story-rules test reaches keel-cloud 349 through -- keel-cloud's OWN
 * classes at the sibling's sha, never a copy. Compiled by {@code evals/story_rules.py} against the sibling's {@code
 * build/classes/java/main} into the run's own work folder (never into the cloud). Never part of the cloud.
 *
 * <p>One JSON object a line on stdin ({@code {op, ...}}), one a line on stdout ({@code {ok, value}} or {@code {ok:
 * false, error}}). The first argument is the sibling's {@code inference-instructions} folder. Ops:
 * <ul>
 *   <li>{@code constants} -- {@code SpokenCap.STORY_PROMPT}, {@code PassageComposer.STORY_WAY / STORY_LIMIT /
 *       STORY_COST}, {@code StoryFollowUps.LONGEST / TOP_LIMITS};</li>
 *   <li>{@code read_request} -- the {@code EXPERIENCE_READ} request on the story's answer or the second round:
 *       {@code ExperienceReading.storyContext(project, text, board, followUps)} (the project is read for the prompt
 *       alone, {@code ScreenContextBuilder.storyPrompt}, which reads nothing of it since 349), then the request as
 *       {@code StoryReader.read} sends it (TopicsSeam's {@code request}, line for line);</li>
 *   <li>{@code interpret_request} -- the {@code INTERPRET} job's request: {@code InferenceJobService.buildRequestPayload}'s
 *       keys ({@code interpretInvitation}'s context: {@code invitation_id}, {@code story} = {@code {prompt, text,
 *       chip}}; no history; {@code input.content} empty, an auto screen; {@code ScreenResponseContracts.contract}),
 *       {@code ExecutorPrompt.SYSTEM_PROMPT} and {@code render}, {@code EnvelopeSchema.of}, {@code
 *       InferenceCharge.INTERPRET.maxTokens()};</li>
 *   <li>{@code plan} -- {@code StoryFollowUps.plan(result, board, null, story, asked)}, the cloud's own plan (the
 *       oracle the Python mirror is held to).</li>
 * </ul>
 * The board is {@code ExperienceTold.Board} as {@code ExperienceReading.board(story)} makes it from a story with topics
 * (spec 349: each topic with the story's {@code rank}; the person {@code StoryTopics.person}'s seven keys).
 */
public final class StoryRulesSeam {

    private static final ObjectMapper OM = new ObjectMapper();
    private static Path instructions;

    private StoryRulesSeam() {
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
                for (Throwable cause = e.getCause(); cause != null && cause != cause.getCause();
                        cause = cause.getCause()) {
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
        Map<String, Object> board = ask.get("board") instanceof Map<?, ?> m ? (Map<String, Object>) m : Map.of();
        return switch (op) {
            case "constants" -> constants();
            case "read_request" -> readRequest(board(board), (String) ask.get("text"),
                    (List<Map<String, Object>>) ask.getOrDefault("follow_ups", List.of()));
            case "interpret_request" -> interpretRequest((String) ask.get("text"));
            case "plan" -> plan(board(board), (Map<String, Object>) ask.get("result"), (String) ask.get("story"),
                    (List<Map<String, Object>>) ask.getOrDefault("asked", List.of()));
            default -> throw new IllegalArgumentException("no op " + op);
        };
    }

    static Map<String, Object> constants() {
        Map<String, Object> out = new LinkedHashMap<>();
        out.put("story_prompt", SpokenCap.STORY_PROMPT);
        out.put("story_way", PassageComposer.STORY_WAY);
        out.put("story_limit", PassageComposer.STORY_LIMIT);
        out.put("story_cost", PassageComposer.STORY_COST);
        out.put("longest", StoryFollowUps.LONGEST);
        out.put("top_limits", StoryFollowUps.TOP_LIMITS);
        return out;
    }

    /** The board as {@code ExperienceReading.board(Story)} builds it from a story with topics (349: with rank). */
    @SuppressWarnings("unchecked")
    static ExperienceTold.Board board(Map<String, Object> c) {
        List<ExperienceTold.Topic> topics = new ArrayList<>();
        int i = 0;
        for (Object one : (List<Object>) c.getOrDefault("topics", List.of())) {
            Map<String, Object> t = (Map<String, Object>) one;
            Integer rank = t.get("rank") instanceof Number n ? n.intValue() : null;
            topics.add(new ExperienceTold.Topic("00000000-0000-4000-8000-" + String.format("%012d", i++),
                    (String) t.get("heading"), (String) t.get("definition"), (String) t.get("excerpt"), false, rank));
        }
        Map<String, Object> person = new LinkedHashMap<>();
        Map<String, Object> p = (Map<String, Object>) c.getOrDefault("person", Map.of());
        for (String key : List.of("actor", "actor_plural", "job", "occasion", "circumstance", "domain", "titles")) {
            person.put(key, "titles".equals(key) ? p.getOrDefault(key, List.of()) : p.get(key));
        }
        return new ExperienceTold.Board((List<String>) c.getOrDefault("steps", List.of()), (String) c.get("act"),
                topics.stream().map(ExperienceTold.Topic::heading).toList(), (String) c.get("cost"), topics, person);
    }

    static Map<String, Object> readRequest(ExperienceTold.Board board, String text, List<Map<String, Object>> followUps)
            throws Exception {
        Map<String, Object> context = ExperienceReading.storyContext(null, text, board, followUps);
        Map<String, Object> contract = StoryContracts.contract(Kind.EXPERIENCE_READ);
        Map<String, Object> payload = new LinkedHashMap<>();
        payload.put("instruction", Files.readString(instructions.resolve(Kind.EXPERIENCE_READ.stem() + ".md")));
        payload.put("context", new LinkedHashMap<>(context));
        payload.put("interaction_history", List.of());
        payload.put("input", Map.of("content", ""));
        payload.put("response_contract", contract);
        Map<String, Object> request = new LinkedHashMap<>();
        request.put("system", ExecutorPrompt.SYSTEM_PROMPT);
        request.put("prompt", ExecutorPrompt.render(payload));
        request.put("envelope", EnvelopeSchema.of(contract));
        request.put("max_tokens", Kind.EXPERIENCE_READ.charge().maxTokens());
        request.put("charge", Kind.EXPERIENCE_READ.charge().name());
        request.put("context", context);
        return request;
    }

    static Map<String, Object> interpretRequest(String text) throws Exception {
        Map<String, Object> story = new LinkedHashMap<>();
        story.put("prompt", ScreenContextBuilder.storyPrompt(null));
        story.put("text", text);
        story.put("chip", null);
        Map<String, Object> context = new LinkedHashMap<>();
        context.put("invitation_id", "9f2c0e4a-7b1d-4c3e-8a6f-183000000001");
        context.put("story", story);
        Map<String, Object> contract = ScreenResponseContracts.contract(InferenceScreen.INTERPRET);
        Map<String, Object> payload = new LinkedHashMap<>();
        payload.put("instruction", Files.readString(instructions.resolve("interpret.md")));
        payload.put("context", new LinkedHashMap<>(context));
        payload.put("interaction_history", List.of());
        payload.put("input", Map.of("content", ""));
        payload.put("response_contract", contract);
        Map<String, Object> request = new LinkedHashMap<>();
        request.put("system", ExecutorPrompt.SYSTEM_PROMPT);
        request.put("prompt", ExecutorPrompt.render(payload));
        request.put("envelope", EnvelopeSchema.of(contract));
        request.put("max_tokens", InferenceCharge.INTERPRET.maxTokens());
        request.put("charge", InferenceCharge.INTERPRET.name());
        request.put("context", context);
        return request;
    }

    static List<Map<String, Object>> plan(ExperienceTold.Board board, Map<String, Object> result, String story,
            List<Map<String, Object>> asked) {
        List<KeptAnswers.FollowUp> served = new ArrayList<>();
        int n = 0;
        for (Map<String, Object> one : asked) {
            Integer k = one.get("k") instanceof Number num ? num.intValue() : null;
            served.add(new KeptAnswers.FollowUp("f" + (++n), (String) one.get("kind"), k, (String) one.get("question"),
                    (String) one.get("answer"), null));
        }
        List<Map<String, Object>> out = new ArrayList<>();
        for (StoryFollowUps.Planned p : StoryFollowUps.plan(result, board, null, story, served)) {
            Map<String, Object> one = new LinkedHashMap<>();
            one.put("kind", p.kind());
            one.put("limitK", p.limitK());
            one.put("costK", p.costK());
            one.put("text", p.text());
            one.put("composed", p.composed());
            out.add(one);
        }
        return out;
    }
}
