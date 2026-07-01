# 779. K-th Symbol in Grammar

## step1

`n`行目の`k`番目の数は、`n - 1`列目の`(k + 1) // 2`番目の数字を置き換えである。
`k`が奇数なら置き換え前の数字であり、偶数なら反転したものである。
これを再帰で求める。

計算量はO(n)。
`n < 30`なので、30 / 10^7 = 3 μs 程度で計算できる。


```python
class Solution:
    def kthGrammar(self, n: int, k: int) -> int:
        if n == 1:
            return 0

        parent = self.kthGrammar(n - 1, (k + 1) // 2)

        if k % 2 == 1:
            return parent
        else:
            return 1 - parent
```

## step2

### step2-1

- `n`と`k`の関係が不正なときはエラーを出したほうがいい
  - https://github.com/kazuki-official/leetcode/pull/47/changes

行`n`の前半は`n-1`と同一で、後半は行`n-1`の反転となっている。

```python
class Solution:
    def kthGrammar(self, n: int, k: int) -> int:
        if k > 2 ** (n - 1):
            raise ValueError("k is out of range")

        if n == 1:
            return 0

        mid = 2 ** (n - 2)
        if k <= mid:
            return self.kthGrammar(n - 1, k)
        else:
            return 1 - self.kthGrammar(n - 1, k - mid)
```

### step2-2

step2の再帰で毎回行われる前半か後半かの判定は、`k-1`の2進表現の各ビットに対応する。
後半に入るたびに反転が1回起きるので、`k-1`の立っているビット数の偶奇で答えが決まる。

```python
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
```


