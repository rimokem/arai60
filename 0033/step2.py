from typing import List, Tuple
from bisect import bisect_left


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def key(x: int) -> Tuple[bool, int]:
            return (x < nums[0], x)

        index = bisect_left(nums, key(target), key=key)
        if index < len(nums) and nums[index] == target:
            return index
        else:
            return -1
