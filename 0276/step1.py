class Solution:
    def num_ways(self, n: int, k: int) -> int:
        if n == 1:
            return k

        total = k * k
        prev_total = k

        for _ in range(3, n + 1):
            total, prev_total = (k - 1) * (total + prev_total), total

        return total
