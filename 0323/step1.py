from collections import defaultdict
from typing import List


class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        node_to_neighbors = defaultdict(list)
        for node1, node2 in edges:
            node_to_neighbors[node1].append(node2)
            node_to_neighbors[node2].append(node1)

        visited = [False] * n

        def explore_connected_nodes(start_node: int) -> None:
            to_visit = [start_node]
            visited[start_node] = True
            while to_visit:
                node = to_visit.pop()
                for neighbor in node_to_neighbors[node]:
                    if not visited[neighbor]:
                        to_visit.append(neighbor)
                        visited[neighbor] = True

        num_components = 0
        for node in range(n):
            if visited[node]:
                continue
            explore_connected_nodes(node)
            num_components += 1
        return num_components
