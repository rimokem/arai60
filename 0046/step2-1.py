from typing import List


class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        permutations = []
        partial_permutation = []
        used = [False] * len(nums)

        def generate_permutations() -> None:
            if len(partial_permutation) == len(nums):
                permutations.append(partial_permutation[:])
                return

            for i in range(len(nums)):
                if used[i]:
                    continue
                used[i] = True
                partial_permutation.append(nums[i])

                generate_permutations()

                partial_permutation.pop()
                used[i] = False

        generate_permutations()
        return permutations
