from collections import deque, defaultdict
from typing import List

class Solution:
    def possibleBipartition(self, n: int, dislikes: List[List[int]]) -> bool:
        adj_list = defaultdict(list)
        for person_a, person_b in dislikes:
            adj_list[person_a].append(person_b)
            adj_list[person_b].append(person_a)
        node_colors = {}
        for current_node in range(1, n + 1):
            if current_node not in node_colors:
                bfs_queue = deque([current_node])
                node_colors[current_node] = 1
                while bfs_queue:
                    popped_node = bfs_queue.popleft()
                    for adjacent_node in adj_list[popped_node]:
                        if adjacent_node in node_colors:
                            if node_colors[adjacent_node] == node_colors[popped_node]:
                                return False
                        else:
                            node_colors[adjacent_node] = -node_colors[popped_node]
                            bfs_queue.append(adjacent_node)
        return True
