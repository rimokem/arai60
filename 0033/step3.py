from typing import List, Tuple


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def key(x: int) -> Tuple[bool, int]:
            return (x < nums[0], x)

        left = 0
        right = len(nums)
        while left < right:
            mid = (left + right) // 2
            if key(nums[mid]) < key(target):
                left = mid + 1
            else:
                right = mid

        if left < len(nums) and nums[left] == target:
            return left
        else:
            return -1
