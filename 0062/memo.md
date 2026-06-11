## 62. Unique Paths

## step1

(n + m - 2)通りから(n-1)個選ぶ組み合わせの問題に帰着できる。

```python
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        a, b = m - 1, n - 1
        k = min(a, b)
        total = a + b
        path = 1
        for i in range(k):
            path = path * (total - i) // (i + 1)
        return path
```


## step2

`math.comb`を使えば組み合わせを計算できる。

動的計画法を用いた方法を考える。
参考: https://github.com/h-masder/Arai60/pull/36/changes

(row, col)までの経路の数を`path_counts[row][col]`とする。

`path_counts[row][col] = path_counts[row - 1][col] + path_counts[row][col - 1]`

で更新すると、正しい経路数が得られる。

最終的に用いるのは、`dp[m - 1][n - 1]`だけである。
また、(row, col)を見ているときに必要なのは、

1. 左のセルの情報
2. 上のセルの情報の

2つだけである。
よって、1次元配列で情報を持てば十分。

`path_counts`

```python
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        if m < n:
            m, n = n, m
        path_counts = [1] * n
        for _ in range(1, m):
            for i in range(1, n):
                path_counts[i] += path_counts[i - 1]
        return path_counts[n - 1]
```

## step3

```python
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        if m < n:
            m, n = n, m
        path_counts = [1] * n
        for _ in range(1, m):
            for i in range(1, n):
                path_counts[i] += path_counts[i - 1]
        return path_counts[n - 1]
```
