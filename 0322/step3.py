from typing import List


class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        min_coins = [float("inf")] * (amount + 1)
        min_coins[0] = 0

        for target in range(1, amount + 1):
            for coin in coins:
                if target - coin < 0:
                    continue
                min_coins[target] = min(min_coins[target], min_coins[target - coin] + 1)

        if min_coins[amount] == float("inf"):
            return -1
        return min_coins[amount]
