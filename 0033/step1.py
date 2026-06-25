from typing import List


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def find_min_index(nums: List[int]) -> int:
            left = 0
            right = len(nums) - 1
            while left < right:
                mid = (left + right) // 2
                if nums[mid] > nums[right]:
                    left = mid + 1
                else:
                    right = mid
            return left

        min_index = find_min_index(nums)

        left = 0
        right = len(nums) - 1
        if target <= nums[right]:
            left = min_index
        else:
            right = min_index - 1

        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return -1

