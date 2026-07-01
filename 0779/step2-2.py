class Solution:
    def kthGrammar(self, n: int, k: int) -> int:
        if k > 2 ** (n - 1):
            raise ValueError("k is out of range")

        k -= 1
        count = 0
        while k:
            count += k & 1
            k >>= 1
        return count % 2
