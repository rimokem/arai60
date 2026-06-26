from typing import List


class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        def is_loadable(capacity: int) -> bool:
            day_count = 1
            total_weight = 0
            for weight in weights:
                if weight > capacity:
                    return False
                if weight + total_weight > capacity:
                    day_count += 1
                    total_weight = 0
                total_weight += weight
            return day_count <= days

        left = 0
        right = sum(weights)

        while left < right:
            mid = (left + right) // 2
            if is_loadable(mid):
                right = mid
            else:
                left = mid + 1

        return left
