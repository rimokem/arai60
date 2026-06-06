# 276. Paint Fence



## step1

n回目の塗り方は、

1. n-1番目と違う色で塗る
2. n-1番目と同じ色で塗る(n-2番目とは違う色)

の2通りがある。

n番目までの組み合わせの数をp(n)とする。
前者の塗り方はn-1番目の色とは違うk-1色から選ぶので、(k-1) * p(n-1)
後者の塗り方はn-2番目の色と違うk-1色から選んで、n-1とn番目を塗ればよいので、 (k-1) * p(n-2)
よって、p(n) = (k-1) * (p(n-1) + p(n-2))

```python
class Solution:
    def num_ways(self, n: int, k: int) -> int:
        if n == 1:
            return k

        total = k * k
        prev_total = k

        for _ in range(3, n + 1):
            total, prev_total = (k - 1) * (total + prev_total), total

        return total
```

## step2

漸化式を行列で表現すると、時間計算量O(log n)で求めることができる。
https://github.com/naoto-iwase/leetcode/pull/35

(p(n), p(n-1)) = (p(n-1), p(n - 2)) T

となるように、行列Tをとると、

(p(n), p(n-1)) = (p(2), p(1)) T^(n-2)

となる。

T^(n-2)は、

T^10 = (T^5)^2
T^5 = T (T^2)^2
T^2 = T * T 

のように指数を半分にしていくと、O(log n)で計算できる。

よって、全体でO(log n)で計算できる。

```python
class Solution:
    def num_ways(self, n: int, k: int) -> int:
        if n == 1:
            return k
        if n == 2:
            return k * k

        transition = [[k - 1, k - 1], [1, 0]]
        powered = self.mat_pow(transition, n - 2)

        return powered[0][0] * (k * k) + powered[0][1] * k

    @staticmethod
    def mat_mul(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
        return [
            [
                a[0][0] * b[0][0] + a[0][1] * b[1][0],
                a[0][0] * b[0][1] + a[0][1] * b[1][1],
            ],
            [
                a[1][0] * b[0][0] + a[1][1] * b[1][0],
                a[1][0] * b[0][1] + a[1][1] * b[1][1],
            ],
        ]

    @staticmethod
    def mat_pow(mat: list[list[int]], n: int) -> list[list[int]]:
        result = [[1, 0], [0, 1]]
        base = mat
        while n > 0:
            if n % 2 == 1:
                result = Solution.mat_mul(result, base)
            base = Solution.mat_mul(base, base)
            n //= 2
        return result
```

## step3

```python
class Solution:
    def num_ways(self, n: int, k: int) -> int:
        if n == 1:
            return k
        if n == 2:
            return k * k

        transition = [[k - 1, k - 1], [1, 0]]
        powered = self.mat_pow(transition, n - 2)

        return powered[0][0] * (k * k) + powered[0][1] * k

    @staticmethod
    def mat_mul(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
        return [
            [
                a[0][0] * b[0][0] + a[0][1] * b[1][0],
                a[0][0] * b[0][1] + a[0][1] * b[1][1],
            ],
            [
                a[1][0] * b[0][0] + a[1][1] * b[1][0],
                a[1][0] * b[0][1] + a[1][1] * b[1][1],
            ],
        ]

    @staticmethod
    def mat_pow(mat: list[list[int]], n: int) -> list[list[int]]:
        result = [[1, 0], [0, 1]]
        base = mat
        while n > 0:
            if n % 2 == 1:
                result = Solution.mat_mul(result, base)
            base = Solution.mat_mul(base, base)
            n //= 2
        return result
```
