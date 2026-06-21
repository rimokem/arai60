from typing import List
from collections import deque


class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        if amount == 0:
            return 0

        queue = deque([(amount, 0)])
        visited = {amount}
        while queue:
            remain, count = queue.popleft()
            for coin in coins:
                next_remain = remain - coin
                if next_remain < 0 or next_remain in visited:
                    continue
                if next_remain == 0:
                    return count + 1
                visited.add(next_remain)
                queue.append((next_remain, count + 1))

        return -1
