# 695. Max Area of Island

## step1 

[前回](https://github.com/rimokem/arai60/pull/17)とほぼ同じ方針で解ける。
違う部分は、

- 各島を探索するときに、土地の数をカウントする
- その時点で一番大きい島の面積を保持しておく

という点くらい。

```python
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        num_rows = len(grid)
        num_cols = len(grid[0])
        visited = [[False] * num_cols for _ in range(num_rows)]

        def calculate_island_area(start_row: int, start_col: int) -> int:
            stack = [(start_row, start_col)]
            area = 0
            while stack:
                row, col = stack.pop()
                if not (0 <= row < num_rows and 0 <= col < num_cols):
                    continue
                if grid[row][col] == 0 or visited[row][col]:
                    continue
                visited[row][col] = True
                area += 1
                stack.extend(
                    [(row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)]
                )
            return area

        max_area = 0
        for row in range(num_rows):
            for col in range(num_cols):
                if grid[row][col] == 0 or visited[row][col]:
                    continue
                area = calculate_island_area(row, col)
                max_area = max(max_area, area)
        return max_area
```

## step2

特に変更なし

```python
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        num_rows = len(grid)
        num_cols = len(grid[0])
        visited = [[False] * num_cols for _ in range(num_rows)]

        def calculate_island_area(start_row: int, start_col: int) -> int:
            stack = [(start_row, start_col)]
            area = 0
            while stack:
                row, col = stack.pop()
                if not (0 <= row < num_rows and 0 <= col < num_cols):
                    continue
                if grid[row][col] == 0 or visited[row][col]:
                    continue
                visited[row][col] = True
                area += 1
                stack.extend(
                    [(row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)]
                )
            return area

        max_area = 0
        for row in range(num_rows):
            for col in range(num_cols):
                if grid[row][col] == 0 or visited[row][col]:
                    continue
                area = calculate_island_area(row, col)
                max_area = max(max_area, area)
        return max_area
```

# step3 

```python
class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        num_rows = len(grid)
        num_cols = len(grid[0])
        visited = [[False] * num_cols for _ in range(num_rows)]

        def calculate_island_area(start_row: int, start_col: int) -> int:
            stack = [(start_row, start_col)]
            area = 0
            while stack:
                row, col = stack.pop()
                if not (0 <= row < num_rows and 0 <= col < num_cols):
                    continue
                if grid[row][col] == 0 or visited[row][col]:
                    continue
                visited[row][col] = True
                area += 1
                stack.extend(
                    [(row - 1, col), (row + 1, col), (row, col - 1), (row, col + 1)]
                )
            return area

        max_area = 0
        for row in range(num_rows):
            for col in range(num_cols):
                if grid[row][col] == 0 or visited[row][col]:
                    continue
                area = calculate_island_area(row, col)
                max_area = max(max_area, area)
        return max_area
```
