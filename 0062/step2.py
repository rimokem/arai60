class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        if m < n:
            m, n = n, m
        path_counts = [1] * n
        for _ in range(1, m):
            for i in range(1, n):
                path_counts[i] += path_counts[i - 1]
        return path_counts[n - 1]
