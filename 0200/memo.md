# 200. Number of Islands

## step1

- 各セルを訪ねて、そこが地面なら隣接する地面を探索するのを繰り返す
  - すべての地面を探索するので、dfsでもbfsでも変わらない

```python
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        visited = set()

        def explore_island(start_row: int, start_col: int) -> None:
            stack = [(start_row, start_col)]
            while stack:
                r, c = stack.pop()
                if not (0 <= r < rows and 0 <= c < cols):
                    continue
                if grid[r][c] != "1" or (r, c) in visited:
                    continue
                visited.add((r, c))
                stack.extend([(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)])

        count = 0
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] != "1" or (row, col) in visited:
                    continue
                explore_island(row, col)
                count += 1
        return count
```

## step2

- `rows, cols`は`num_rows, num_cols`とした方が意図が分かりやすい
- `count`も`num_islands`とした方が分かりやすい
  - https://github.com/Manato110/LeetCode-arai60/pull/17#discussion_r3044350198

- `WATER = "0"`、`LAND = "1"`と定数にするのが分かりやすいと思った
- https://github.com/dorxyxki/arai60/pull/17/changes


`visited`をsetではなくて、boolの二次元配列で管理している人がそこそこいた。
ハッシュ計算を毎回はさむsetよりも、直接アクセスできる二次元配列のほうがパフォーマンスが良さそう。
`bench.py`(LLMで実装)で比較したところ、以下のような結果になった。

```bash
Grid: 500x500
  set:    0.1214s per run
  bool:   0.0790s per run
  ratio:  set/bool = 1.54x
Grid: 1000x1000
  set:    0.5947s per run
  bool:   0.3316s per run
  ratio:  set/bool = 1.79x
Grid: 1500x1500
  set:    1.3888s per run
  bool:   0.7563s per run
  ratio:  set/bool = 1.84x
Grid: 2000x2000
  set:    2.7164s per run
  bool:   1.3823s per run
  ratio:  set/bool = 1.97x
```

`grid`が大きくなると、無視できない差が生じている。
よって、boolの二次元配列で実装する。

```python
class Solution:
    WATER = "0"
    LAND = "1"

    def numIslands(self, grid: List[List[str]]) -> int:
        num_rows, num_cols = len(grid), len(grid[0])
        visited = [[False] * num_cols for _ in range(num_rows)]

        def explore_island(start_row: int, start_col: int) -> None:
            stack = [(start_row, start_col)]
            while stack:
                r, c = stack.pop()
                if not (0 <= r < num_rows and 0 <= c < num_cols):
                    continue
                if grid[r][c] == self.WATER or visited[r][c]:
                    continue
                visited[r][c] = True
                stack.extend([(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)])

        num_islands = 0
        for row in range(num_rows):
            for col in range(num_cols):
                if grid[row][col] == self.WATER or visited[row][col]:
                    continue
                explore_island(row, col)
                num_islands += 1
        return num_islands
```


## step3

- `num_rows`と`num_cols`を別の行で宣言するように変更
- `explore_island`内の`r`を`row`に、`c`を`col`に変更


```python
class Solution:
    WATER = "0"
    LAND = "1"

    def numIslands(self, grid: List[List[str]]) -> int:
        num_rows = len(grid)
        num_cols = len(grid[0])
        visited = [[False] * num_cols for _ in range(num_rows)]

        def explore_island(start_row: int, start_col: int) -> None:
            stack = [(start_row, start_col)]
            while stack:
                row, col = stack.pop()
                if not (0 <= row < num_rows and 0 <= col < num_cols):
                    continue
                if grid[row][col] == self.WATER or visited[row][col]:
                    continue
                visited[row][col] = True
                stack.extend(
                    [(row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)]
                )

        num_islands = 0
        for row in range(num_rows):
            for col in range(num_cols):
                if grid[row][col] == self.WATER or visited[row][col]:
                    continue
                explore_island(row, col)
                num_islands += 1
        return num_islands
```
