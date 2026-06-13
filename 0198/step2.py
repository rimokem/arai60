from typing import List
from functools import cache


class Solution:
    def rob(self, nums: List[int]) -> int:
        @cache
        def rob_through(i: int) -> int:
            if i < 0:
                return 0
            return max(rob_through(i - 1), rob_through(i - 2) + nums[i])

        return rob_through(len(nums) - 1)
