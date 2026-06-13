# 198. House Robber

## step1

`A[i]`が「i番目まで見たときの合計の最大値」となる`A`を用意する。

`A[i] = max(A[i-1], A[i-2] + nums[i])`

で更新していくと`A`の最後の要素が答えとなる。

```python
class Solution:
    def rob(self, nums: List[int]) -> int:
        prev_max = 0
        current_max = 0
        for num in nums:
            prev_max, current_max = current_max, max(current_max, prev_max + num)

        return current_max
```

## step2

再帰版

```python
class Solution:
    def rob(self, nums: List[int]) -> int:
        @cache
        def rob_through(i: int) -> int:
            if i < 0:
                return 0
            return max(rob_through(i - 1), rob_through(i - 2) + nums[i])

        return rob_through(len(nums) - 1)
```

## step3

```python
class Solution:
    def rob(self, nums: List[int]) -> int:
        @cache
        def rob_through(i: int) -> int:
            if i < 0:
                return 0
            return max(rob_through(i - 1), rob_through(i - 2) + nums[i])

        return rob_through(len(nums) - 1)
```
```
