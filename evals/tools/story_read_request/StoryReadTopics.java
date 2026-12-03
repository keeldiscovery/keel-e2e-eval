package keel.eval.story;

import com.keeldiscovery.cloud.application.ExperienceReading;
import com.keeldiscovery.cloud.domain.project.ExperienceTold;
import com.keeldiscovery.cloud.domain.story.Story;
import java.lang.reflect.Method;
import java.time.Instant;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

/**
 * keel-e2e-eval spec 181 (FR-4, keel-cloud 308 FR-1): one of spec 180's contexts read on the board by topic, as {@code
 * ExperienceReading.storyContext} builds it -- the story's slots (the context's way, rows and cost, the person, one
 * topic per row) made a {@code Story}, its board {@code ExperienceReading.board(story)} and the view {@code
 * ExperienceReading.boardView} (called as it is, package-private there), the context {@code story}, {@code person},
 * {@code board}, {@code follow_ups}, {@code answers} in that order. Compiled by {@code evals/story_reads.py} only against
 * a keel-cloud carrying contract 114; never part of the cloud.
 */
public final class StoryReadTopics {

    private StoryReadTopics() {
    }

    /** The context on the board by topic: one topic per row of the fixture's board, the person beside it. */
    @SuppressWarnings("unchecked")
    public static Map<String, Object> byTopic(Map<String, Object> context, Map<String, Object> spec) throws Exception {
        Map<String, Object> board = (Map<String, Object>) context.get("board");
        Map<String, Object> person = (Map<String, Object>) spec.get("person");
        List<Map<String, Object>> topics = (List<Map<String, Object>>) spec.get("topics");
        List<String> rows = new ArrayList<>();
        for (Object one : (List<Object>) board.get("limits")) {
            rows.add(String.valueOf(((Map<String, Object>) one).get("limit")));
        }
        if (topics.size() != rows.size()) {
            throw new IllegalArgumentException("one topic per row: " + topics.size() + " topics for " + rows.size());
        }
        List<Story.Topic> made = new ArrayList<>();
        for (int k = 0; k < topics.size(); k++) {
            Map<String, Object> t = topics.get(k);
            made.add(new Story.Topic("00000000-0000-4000-8000-" + String.format("%012d", k), (String) t.get("heading"),
                    (String) t.get("definition"), (String) t.get("excerpt"), List.of(k)));
        }
        List<String> steps = new ArrayList<>();
        for (Object s : (List<Object>) board.getOrDefault("steps", List.of())) {
            steps.add(String.valueOf(s));
        }
        String cost = (String) board.get("cost");
        List<String> titles = new ArrayList<>();
        for (Object t : (List<Object>) person.getOrDefault("titles", List.of())) {
            titles.add(String.valueOf(t));
        }
        Story.Slots slots = new Story.Slots((String) person.get("actor"), (String) person.get("actor_plural"),
                List.of(), (String) person.get("actor_plural"), (String) person.get("job"),
                (String) person.get("circumstance"), (String) person.get("occasion"), null, "", null,
                new Story.LookHint(titles, null, (String) person.get("domain")), steps, (String) board.get("act"), rows,
                true, cost, null, null, false, List.of(), false, cost == null ? List.of() : List.of(cost), made,
                List.of());
        ExperienceTold.Board told = ExperienceReading.board(new Story(Map.of(), List.of(), slots, Instant.EPOCH, null));
        Method view = ExperienceReading.class.getDeclaredMethod("boardView", ExperienceTold.Board.class);
        view.setAccessible(true);
        Map<String, Object> out = new LinkedHashMap<>();
        out.put("story", context.get("story"));
        if (told.person() != null) {
            out.put("person", told.person());
        }
        out.put("board", view.invoke(null, told));
        out.put("follow_ups", context.getOrDefault("follow_ups", List.of()));
        out.put("answers", context.getOrDefault("answers", List.of()));
        return out;
    }
}
