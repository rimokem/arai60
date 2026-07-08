from typing import List


class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        if not nums:
            return [[]]

        permutations = []
        for i, num in enumerate(nums):
            rest = nums[:i] + nums[i + 1 :]
            permutations.extend([num] + p for p in self.permute(rest))
        return permutations
