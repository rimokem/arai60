# 53. Maximum Subarray

## step1

`nums`のi番目までの部分配列でi番目を含むものの和の最大値を`dp[i]`とする。

`dp[i] = max(dp[i-1] + nums[i], nums[i])`

を使って更新していくと、`dp`における最大値が答えとなる。


```python
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        current_sum = nums[0]
        best_sum = nums[0]
        for i in range(1, len(nums)):
            current_sum = max(nums[i], current_sum + nums[i])
            best_sum = max(best_sum, current_sum)

        return best_sum
```

## step2

分割統治法で解いてみる。

https://github.com/mamo3gr/arai60/blob/53_maximum-subarray/53_maximum-subarray/step2.py

計算量はO(n log n)(step1 だと O(n))かかり、アルゴリムも step1 のほうが分かりやすいと感じた。

```python
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        def helper(left: int, right: int) -> int:
            if left == right:
                return nums[left]

            mid = (left + right) // 2

            left_max = helper(left, mid)
            right_max = helper(mid + 1, right)

            left_sum = float("-inf")
            current_sum = 0
            for i in range(mid, left - 1, -1):
                current_sum += nums[i]
                left_sum = max(left_sum, current_sum)

            right_sum = 0
            current_sum = 0
            for i in range(mid + 1, right + 1):
                current_sum += nums[i]
                right_sum = max(right_sum, current_sum)

            cross_max = left_sum + right_sum

            return max(left_max, right_max, cross_max)

        return helper(0, len(nums) - 1)
```

## step3

```python
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        def helper(left: int, right: int) -> int:
            if left == right:
                return nums[left]

            mid = (left + right) // 2

            left_max = helper(left, mid)
            right_max = helper(mid + 1, right)

            left_sum = float("-inf")
            current_sum = 0
            for i in range(mid, left - 1, -1):
                current_sum += nums[i]
                left_sum = max(left_sum, current_sum)

            right_sum = float("-inf")
            current_sum = 0
            for i in range(mid + 1, right + 1):
                current_sum += nums[i]
                right_sum = max(right_sum, current_sum)

            cross_max = left_sum + right_sum

            return max(left_max, right_max, cross_max)

        return helper(0, len(nums) - 1)
```
