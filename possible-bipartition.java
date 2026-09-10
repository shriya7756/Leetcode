import java.util.ArrayList;
import java.util.HashMap;
import java.util.LinkedList;
import java.util.List;
import java.util.Map;
import java.util.Queue;

class Solution {
    public boolean possibleBipartition(int total_people, int[][] dislike_pairs) {
        Map<Integer, List<Integer>> graph_mapping = new HashMap<>();
        for (int[] pair_item : dislike_pairs) {
            int node_alpha = pair_item[0];
            int node_beta = pair_item[1];
            graph_mapping.computeIfAbsent(node_alpha, k -> new ArrayList<>()).add(node_beta);
            graph_mapping.computeIfAbsent(node_beta, k -> new ArrayList<>()).add(node_alpha);
        }
        Map<Integer, Integer> color_registry = new HashMap<>();
        for (int person_id = 1; person_id <= total_people; person_id++) {
            if (!color_registry.containsKey(person_id)) {
                Queue<Integer> traversal_queue = new LinkedList<>();
                traversal_queue.offer(person_id);
                color_registry.put(person_id, 1);
                while (!traversal_queue.isEmpty()) {
                    int active_node = traversal_queue.poll();
                    List<Integer> connected_list = graph_mapping.getOrDefault(active_node, new ArrayList<>());
                    for (int target_node : connected_list) {
                        if (color_registry.containsKey(target_node)) {
                            if (color_registry.get(target_node).equals(color_registry.get(active_node))) {
                                return false;
                            }
                        } else {
                            color_registry.put(target_node, -color_registry.get(active_node));
                            traversal_queue.offer(target_node);
                        }
                    }
                }
            }
        }
        return true;
    }
}
