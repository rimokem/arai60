class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n < 0:
            x = 1 / x
            n = -n

        result = 1.0
        base = x
        remaining = n
        while remaining > 0:
            if remaining & 1:
                result *= base

            base *= base
            remaining >>= 1

        return result
