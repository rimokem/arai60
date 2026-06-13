from typing import List


class Solution:
    def rob(self, nums: List[int]) -> int:
        prev_max = 0
        current_max = 0
        for num in nums:
            prev_max, current_max = current_max, max(current_max, prev_max + num)

        return current_max
