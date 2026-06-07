from typing import List


class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        length = len(nums)
        subsequence_lengths = [1] * length

        for i in range(length):
            for j in range(i):
                if nums[i] > nums[j]:
                    subsequence_lengths[i] = max(
                        subsequence_lengths[i], subsequence_lengths[j] + 1
                    )

        return max(subsequence_lengths)
