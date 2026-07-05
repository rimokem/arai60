from typing import List


class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        min_length = float("inf")
        total = 0
        left = 0
        for right in range(len(nums)):
            total += nums[right]
            if total < target:
                continue

            while total - nums[left] >= target:
                total -= nums[left]
                left += 1
            min_length = min(min_length, right - left + 1)

        if min_length == float("inf"):
            return 0
        return min_length
