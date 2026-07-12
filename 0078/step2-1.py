from typing import List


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
