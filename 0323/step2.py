from typing import List


class UnionFind:
    def __init__(self, n: int):
        self._parents = [i for i in range(n)]
        self._rank = [0] * n

    def find(self, x: int) -> int:
        if self._parents[x] != x:
            self._parents[x] = self.find(self._parents[x])
        return self._parents[x]

    def union(self, x: int, y: int) -> None:
        parent_x = self.find(x)
        parent_y = self.find(y)
        if parent_x == parent_y:
            return

        if self._rank[parent_x] < self._rank[parent_y]:
            parent_x, parent_y = parent_y, parent_x
        self._parents[parent_y] = parent_x
        if self._rank[parent_x] == self._rank[parent_y]:
            self._rank[parent_x] += 1


class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        union_find = UnionFind(n)
        for node1, node2 in edges:
            union_find.union(node1, node2)

        num_components = 0
        for node in range(n):
            if union_find.find(node) == node:
                num_components += 1

        return num_components
