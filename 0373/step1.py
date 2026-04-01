from typing import List
import heapq


class Solution:
    def kSmallestPairs(
        self, nums1: List[int], nums2: List[int], k: int
    ) -> List[List[int]]:
        visited = {(0, 0)}
        heap = [(nums1[0] + nums2[0], 0, 0)]
        kth_smallest_pairs = []
        while len(kth_smallest_pairs) < k:
            _, i, j = heapq.heappop(heap)
            kth_smallest_pairs.append([nums1[i], nums2[j]])
            if i + 1 < len(nums1) and (i + 1, j) not in visited:
                heapq.heappush(heap, (nums1[i + 1] + nums2[j], i + 1, j))
                visited.add((i + 1, j))
            if j + 1 < len(nums2) and (i, j + 1) not in visited:
                heapq.heappush(heap, (nums1[i] + nums2[j + 1], i, j + 1))
                visited.add((i, j + 1))

        return kth_smallest_pairs
