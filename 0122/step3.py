from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if not prices:
            return 0

        days = len(prices)
        hold = [0] * days
        cash = [0] * days

        hold[0] = -prices[0]
        cash[0] = 0

        for i in range(1, days):
            hold[i] = max(hold[i - 1], cash[i - 1] - prices[i])
            cash[i] = max(cash[i - 1], hold[i - 1] + prices[i])

        return cash[days - 1]
