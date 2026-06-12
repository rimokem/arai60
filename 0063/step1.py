from typing import List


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
