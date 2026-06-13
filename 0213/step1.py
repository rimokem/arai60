from typing import List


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
