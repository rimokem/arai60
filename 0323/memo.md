# 323. Number of Connected Components in an Undirected Graph

## step1

- DFS/BFSで各ノードを見ればよい。
- キーをノード、値を隣接するノードのリストとした辞書を探索前に用意する
- 時間計算量O(V + E), 空間計算量(V + E) (V: ノードの数、E: 辺の数)

```python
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
```

## step2

step1のコードは問題なさそう。

Union-Findについて知らなかったので調べた。(https://en.wikipedia.org/wiki/Disjoint-set_data_structure#Finding_set_representatives)

- ある集合を互いに素な部分集合に分割した状態を保持するデータ構造
- findとunionの2つの操作ができる
  - find: 集合の代表元を返す
  - union: 2つの集合を統合する
- どちらの操作も時間計算量O(α(n))で実装可能
  - α(n)は逆アッカーマン関数であり、ほぼ定数と見なせるらしい

実装では、各集合を有向木で表現する。
各ノードが親へのポインタを持ち、根が集合の代表元。

- find:
  - 親ポインタを根までたどって代表元を返す
  - 同時に、たどった経路上のノードをすべて根に直接つなぎ直す（経路圧縮）
  - これにより以降のfindが速くなる
- union: 
  - 2つの集合の代表元を比較し、異なれば一方を他方の子にする
  - 木の高さを小さく保つため、浅い木を深い木の下につなぐ

```python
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
```

## step3

```python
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
```
