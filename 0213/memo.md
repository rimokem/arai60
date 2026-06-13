# 213. House Robber II

## step1

最適となるのは、

- `nums[0]`を含む
- `nums[0]`を含まない

のどちらかの場合である。

- 前者は、`nums[0] + rob(nums[2:-2])`
- 後者は、`rob(nums[1:])`

と表されるので、こららのうち大きいほうが解である。

```python
class Solution:
    def rob(self, nums: List[int]) -> int:
        num_houses = len(nums)

        def rob_range(left: int, right: int) -> int:
            if left > right:
                return 0

            prev_max = 0
            current_max = 0
            for i in range(left, right + 1):
                prev_max, current_max = (
                    current_max,
                    max(current_max, prev_max + nums[i]),
                )
            return current_max

        max_include_start = nums[0] + rob_range(2, num_houses - 2)
        max_exclude_start = rob_range(1, num_houses - 1)

        return max(max_include_start, max_exclude_start)
```

## step2

先頭を除外or末尾を除外で場合分けする方針もある。
このとき、`max(rob(nums[0:-2]), rob[1:])`とシンプルに書ける。
ただし、要素数が1のときは特別扱いする必要がある。

```python
class Solution:
    def rob(self, nums: List[int]) -> int:
        num_houses = len(nums)
        if num_houses == 0:
            return 0
        if num_houses == 1:
            return nums[0]

        def rob_range(left: int, right: int) -> int:
            if left > right:
                return 0

            prev_max = 0
            current_max = 0
            for i in range(left, right + 1):
                prev_max, current_max = (
                    current_max,
                    max(current_max, prev_max + nums[i]),
                )
            return current_max

        return max(rob_range(0, num_houses - 2), rob_range(1, num_houses - 1))
```

## step3

```python
class Solution:
    def rob(self, nums: List[int]) -> int:
        num_houses = len(nums)
        if num_houses == 0:
            return 0
        if num_houses == 1:
            return nums[0]

        def rob_range(left: int, right: int) -> int:
            if left > right:
                return 0

            prev_max = 0
            current_max = 0

            for i in range(left, right + 1):
                prev_max, current_max = (
                    current_max,
                    max(current_max, prev_max + nums[i]),
                )

            return current_max

        return max(rob_range(0, num_houses - 2), rob_range(1, num_houses - 1))
```
