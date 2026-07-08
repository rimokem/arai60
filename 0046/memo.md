# 46. Permutations

## step1

`nums`から`nums[i]`を除いた配列を`rest`とする。
`nums[i]`を先頭とした順列は、`rest`から生成される順列の先頭に`nums[i]`をつけたものである。
これを再帰で処理する。

かかる時間をT(n)とする。
n回のループの中で、

1. `rest`を作成(O(n))
2. `rest`これを再帰的に処理(T(n-1))
3. `rest`から生成された各順列に対して、先頭に要素を加えたリストを生成(O(n) * (n-1)!)

三番目が支配的なので、ループ一回辺りのコストはおよそ T(n-1) + O(n) * (n-1)!

T(n) = n (T(n-1) + O(n) * (n-1)!)
     = n * T(n-1) + O(n) * n!
     = n * (n-1) * (T(n-2) + (n-2)! * O(n)) + O(n) * n!
     = n(n-1) * T(n-2) + O(n) * n! + O(n) * n!
     = ...
     = n! + n * O(n) * n!
     = O(n^2 * n!)

`n <= 6`なので、およそ25000ステップ。
実行時間は2.5ms程度。


```python
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        if not nums:
            return [[]]

        permutations = []
        for i, num in enumerate(nums):
            rest = nums[:i] + nums[i + 1 :]
            permutations.extend([num] + p for p in self.permute(rest))
        return permutations
```

## step2

## step2-1

https://github.com/kazuki-official/leetcode/pull/51/changes

バックトラッキングでの解答。
毎回スライスのコピーを作らないで済む。

```python
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        permutations = []
        partial_permutation = []
        used = [False] * len(nums)

        def generate_permutations() -> None:
            if len(partial_permutation) == len(nums):
                permutations.append(partial_permutation[:])
                return

            for i in range(len(nums)):
                if used[i]:
                    continue
                used[i] = True
                partial_permutation.append(nums[i])

                generate_permutations()

                partial_permutation.pop()
                used[i] = False

        generate_permutations()
        return permutations
```

## step2-2

ループでの解答。
個人的には再帰より素直だと思った。

```python
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        permutations = [[]]

        for num in nums:
            new_permutations = []
            for permutation in permutations:
                for i in range(len(permutation) + 1):
                    new_permutation = permutation[:]
                    new_permutation.insert(i, num)
                    new_permutations.append(new_permutation)
            permutations = new_permutations

        return permutations
```
