from typing import List


class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        prefix_sums = [0] * (len(nums) + 1)
        for i in range(len(nums)):
            prefix_sums[i + 1] = prefix_sums[i] + nums[i]

        def find_min_right(left: int) -> int:
            lo = left
            hi = len(nums)
            while lo < hi:
                mid = (lo + hi) // 2
                if prefix_sums[mid] - prefix_sums[left] >= target:
                    hi = mid
                else:
                    lo = mid + 1
            right = lo
            return right

        min_length = float("inf")
        for left in range(len(nums)):
            if prefix_sums[-1] - prefix_sums[left] < target:
                break

            right = find_min_right(left)
            min_length = min(min_length, right - left)

        if min_length == float("inf"):
            return 0

        return min_length
