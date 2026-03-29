import heapq
from typing import List


class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.largest_k = nums
        heapq.heapify(self.largest_k)
        while len(self.largest_k) > k:
            heapq.heappop(self.largest_k)

    def add(self, val: int) -> int:
        heapq.heappush(self.largest_k, val)
        if len(self.largest_k) > self.k:
            heapq.heappop(self.largest_k)
        return self.largest_k[0]


# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)
