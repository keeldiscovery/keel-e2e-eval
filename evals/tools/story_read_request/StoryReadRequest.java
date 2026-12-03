package keel.eval.story;

import com.fasterxml.jackson.databind.ObjectMapper;
import com.keeldiscovery.cloud.application.EnvelopeSchema;
import com.keeldiscovery.cloud.application.ExecutorPrompt;
import com.keeldiscovery.cloud.application.story.StoryContracts;
import com.keeldiscovery.cloud.application.story.StoryReadings;
import com.keeldiscovery.cloud.domain.connect.InferenceCharge;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/**
 * keel-e2e-eval spec 180 (FR-2): the EXPERIENCE_READ request EXACTLY as keel-cloud sends it, built by the cloud's own
 * classes -- {@code ExecutorPrompt.SYSTEM_PROMPT}, {@code ExecutorPrompt.render} of the payload (the instruction, the
 * context, no history, an empty input, the response contract {@code StoryContracts.contract(EXPERIENCE_READ)} as it
 * is), {@code EnvelopeSchema.of} as the {@code StructuredOutput} tool's schema, {@code
 * InferenceCharge.EXPERIENCE_READ.maxTokens()}. Compiled by {@code evals/story_reads.py} against the keel-cloud
 * sibling's {@code build/classes/java/main}; never part of the cloud. Arguments: {@code [--topics <file>]}, the
 * instruction file, then the context files; one JSON object on stdout keyed by the context file's stem, each {@code
 * {system, prompt, envelope, max_tokens, context}} (the context as sent). The payload's KEEL-DATA fence carries a fresh
 * nonce each render, as the cloud's does.
 *
 * <p>Spec 181 (FR-4, keel-cloud 308 FR-1): with {@code --topics}, a context whose case prefix (the stem before its
 * first {@code -}) names a board there is read on the board by topic -- {@code StoryReadTopics.byTopic}, compiled beside
 * this class only against a keel-cloud that carries 308.
 */
public final class StoryReadRequest {

    private StoryReadRequest() {
    }

    @SuppressWarnings("unchecked")
    public static void main(String[] args) throws Exception {
        ObjectMapper om = new ObjectMapper();
        int at = 0;
        Map<String, Object> boards = Map.of();
        if (args.length > 1 && "--topics".equals(args[0])) {
            boards = om.readValue(Files.readString(Path.of(args[1])), LinkedHashMap.class);
            at = 2;
        }
        String instruction = Files.readString(Path.of(args[at]));
        Map<String, Object> contract = StoryContracts.contract(StoryReadings.Kind.EXPERIENCE_READ);
        Map<String, Object> all = new LinkedHashMap<>();
        for (int i = at + 1; i < args.length; i++) {
            Path file = Path.of(args[i]);
            String name = file.getFileName().toString();
            String stem = name.endsWith(".json") ? name.substring(0, name.length() - 5) : name;
            Map<String, Object> context = om.readValue(Files.readString(file), LinkedHashMap.class);
            String prefix = stem.contains("-") ? stem.substring(0, stem.indexOf('-')) : stem;
            if (boards.get(prefix) instanceof Map<?, ?> board) {
                // spec 181: compiled only against a keel-cloud with 308 (its Board carries the person and the topics)
                context = (Map<String, Object>) Class.forName("keel.eval.story.StoryReadTopics")
                        .getMethod("byTopic", Map.class, Map.class).invoke(null, context, board);
            }
            Map<String, Object> payload = new LinkedHashMap<>();
            payload.put("instruction", instruction);
            payload.put("context", context);
            payload.put("interaction_history", List.of());
            payload.put("input", Map.of("content", ""));
            payload.put("response_contract", contract);
            Map<String, Object> request = new LinkedHashMap<>();
            request.put("system", ExecutorPrompt.SYSTEM_PROMPT);
            request.put("prompt", ExecutorPrompt.render(payload));
            request.put("envelope", EnvelopeSchema.of(contract));
            request.put("max_tokens", InferenceCharge.EXPERIENCE_READ.maxTokens());
            request.put("context", context);
            all.put(stem, request);
        }
        System.out.println(om.writeValueAsString(all));
    }
}
