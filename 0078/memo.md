## 78. Subsets

## step1

`[[]]`(空集合のみ)を初期状態とする。
`nums`から１つ要素を取り出し、それを加えた部分集合を追加する、というのを繰り返す。

例
`nums = [1, 2, 3]`とする。

- 初期状態: `[[]]`
- `1`を追加: `[[], [1]]`
- `2`を追加: `[[], [1], [2], [1,2]]`
- `3`を追加: `[[], [1], [2], [1,2], [3], [1, 3], [2, 3], [1, 2, 3]]`


```python
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = [[]]
        for num in nums:
            new_subsets = [subset + [num] for subset in result]
            result.extend(new_subsets)
        return result
```

## step2

### step2-1

https://github.com/kazuki-official/leetcode/pull/52/changes

バックトラックでの解法。

```python
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        subset = []

        def generate_subsets(start: int) -> None:
            if start == len(nums):
                result.append(subset[:])
                return
            generate_subsets(start + 1)
            subset.append(nums[start])
            generate_subsets(start + 1)
            subset.pop()

        generate_subsets(0)
        return result
```

### step2-2

https://github.com/Manato110/LeetCode-arai60/pull/52/changes

ビットマスクを利用した解法。
組み合わせを全探索したいときに、汎用的に使えそう。

```python
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        result = []
        for mask in range(1 << n):
            subset = []
            for i in range(n):
                if mask & (1 << i):
                    subset.append(nums[i])
            result.append(subset)
        return result
```
