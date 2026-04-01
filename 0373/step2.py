from typing import List
import heapq


class Solution:
    def kSmallestPairs(
        self, nums1: List[int], nums2: List[int], k: int
    ) -> List[List[int]]:
        visited = {(0, 0)}
        candidates = [(nums1[0] + nums2[0], 0, 0)]

        def try_push(i: int, j: int) -> None:
            if i < len(nums1) and j < len(nums2) and (i, j) not in visited:
                heapq.heappush(candidates, (nums1[i] + nums2[j], i, j))
                visited.add((i, j))

        kth_smallest_pairs = []
        while len(kth_smallest_pairs) < k:
            _, i, j = heapq.heappop(candidates)
            kth_smallest_pairs.append([nums1[i], nums2[j]])
            try_push(i + 1, j)
            try_push(i, j + 1)
            if i == len(nums1) - 1 and j == len(nums2) - 1:
                break

        return kth_smallest_pairs
