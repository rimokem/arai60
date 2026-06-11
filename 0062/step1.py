class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        a, b = m - 1, n - 1
        k = min(a, b)
        total = a + b
        path = 1
        for i in range(k):
            path = path * (total - i) // (i + 1)
        return path
