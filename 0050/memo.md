# 50. Pow(x,n)

## step1

x^(2n) = (x^2)^n
x^(2n+1) = x * (x^2)^n

上記の関係を用いると指数が一回ごとに半分になるので、O(log n)で計算できる。

```python
class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n == 0:
            return 1.0
        if n < 0:
            return self.myPow(1 / x, -n)

        if n % 2 == 0:
            return self.myPow(x * x, n // 2)
        else:
            return x * self.myPow(x * x, n // 2)
```

## step2

ビット演算を用いたループでの解答を参考にする。
(https://github.com/h-masder/Arai60/pull/48/changes)

任意の正整数 `n` は二進数で表せる。
例えば `n == 13` なら `1101` である。
これを用いて13は2のべき乗の和に分解できる。

13 = 2^3 + 2^2 + 2^0  (= 8 + 4 + 1)

累乗の性質より、指数をそのまま分解できる。

x^13 = x^8 * x^4 * x^1

つまり、n の二進数を右端のビットから順に見ていき、k 番目（0始まり）のビットが 1 なら x^(2^k) を結果に掛けるのを繰り返すと累乗が求められる。

x^(2^k) の列は、各項は前の項を自乗するだけで得られる。

x^1 → x^2 = x^1 * x^1 → x^4 = x^2 * x^2 → x^8 = x^4 * x^4

ビットの走査も自乗も n のビット数分で終わるため、計算全体は O(log n) で済む。

```python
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
```
