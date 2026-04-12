from typing import List


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_to_count = {}
        for n in nums:
            if n not in num_to_count:
                num_to_count[n] = 1
            else:
                num_to_count[n] += 1

        sorted_nums = sorted(num_to_count, key=num_to_count.get, reverse=True)
        return sorted_nums[:k]
