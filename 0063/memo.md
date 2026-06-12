# 63. Unique Paths II

## step1

[前回](https://leetcode.com/problems/unique-paths/)の動的計画法とほぼ同じ方針。
変更点は以下の二点。

- 障害物があるセルへの経路は0にする
- `grid[0][i]`、`grid[i][0]`に障害物があるとき、以降のiへの経路は0にする

```python
class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        num_rows = len(obstacleGrid)
        num_cols = len(obstacleGrid[0])

        path_counts = [0] * num_cols
        path_counts[0] = 1

        for row in range(num_rows):
            if obstacleGrid[row][0] == 1:
                path_counts[0] = 0

            for col in range(1, num_cols):
                if obstacleGrid[row][col] == 1:
                    path_counts[col] = 0
                    continue

                path_counts[col] += path_counts[col - 1]

        return path_counts[num_cols - 1]
```

## step2

再帰を使った方法
参考: https://github.com/kitano-kazuki/leetcode/pull/34/changes

```python
class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        num_rows = len(obstacleGrid)
        num_cols = len(obstacleGrid[0])

        @cache
        def helper(row: int, col: int) -> int:
            if row < 0 or col < 0:
                return 0
            if obstacleGrid[row][col] == 1:
                return 0
            if row == 0 and col == 0:
                return 1

            return helper(row - 1, col) + helper(row, col - 1)

        return helper(num_rows - 1, num_cols - 1)
```

## step3

```python
class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        num_rows = len(obstacleGrid)
        num_cols = len(obstacleGrid[0])

        @cache
        def helper(row: int, col: int) -> int:
            if row < 0 or col < 0:
                return 0
            if obstacleGrid[row][col] == 1:
                return 0
            if row == 0 and col == 0:
                return 1

            return helper(row - 1, col) + helper(row, col - 1)

        return helper(num_rows - 1, num_cols - 1)
```
