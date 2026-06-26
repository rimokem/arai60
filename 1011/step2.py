from typing import List


class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        def is_shippable(capacity: int) -> bool:
            day_count = 1
            loaded = 0
            for weight in weights:
                if weight + loaded > capacity:
                    day_count += 1
                    loaded = 0
                loaded += weight
            return day_count <= days

        min_capacity = max(weights)
        max_capacity = sum(weights)

        while min_capacity < max_capacity:
            mid = (min_capacity + max_capacity) // 2
            if is_shippable(mid):
                max_capacity = mid
            else:
                min_capacity = mid + 1

        return min_capacity
