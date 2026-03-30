from typing import List
import heapq


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_to_count = {}
        for n in nums:
            num_to_count[n] = num_to_count.get(n, 0) + 1

        top_k = []
        for n, freq in num_to_count.items():
            heapq.heappush(top_k, (freq, n))
            if len(top_k) > k:
                heapq.heappop(top_k)

        top_k_sorted = []
        while top_k:
            top_k_sorted.append(heapq.heappop(top_k))

        return [n for _, n in reversed(top_k_sorted)]
