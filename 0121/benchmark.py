import random
import sys
import timeit
from typing import List


class S1:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = float("inf")
        max_profit = 0
        for price in prices:
            min_price = min(min_price, price)
            max_profit = max(max_profit, price - min_price)
        return max_profit


class S2:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = float("inf")
        max_profit = 0
        for price in prices:
            if price < min_price:
                min_price = price
            profit = price - min_price
            if profit > max_profit:
                max_profit = profit
        return max_profit


def main() -> None:
    random.seed(0)
    prices = [random.randint(0, 10000) for _ in range(100000)]

    s1, s2 = S1(), S2()
    assert s1.maxProfit(prices) == s2.maxProfit(prices)

    n = 100
    t1 = timeit.timeit(lambda: s1.maxProfit(prices), number=n)
    t2 = timeit.timeit(lambda: s2.maxProfit(prices), number=n)
    print(f"step1 (min/max): {t1 / n * 1000:.2f} ms/run")
    print(f"step2 (if):      {t2 / n * 1000:.2f} ms/run")
    print(f"step1/step2 ratio: {t1 / t2:.2f}x")
    print(sys.version)


if __name__ == "__main__":
    main()
