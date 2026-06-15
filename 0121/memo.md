# 121. Best Time to Buy and Sell Stock

## step1

左から配列を操作する。
その際に「それまでの最小値」と「現在値と最小値の差分」を保持しておく。
差分の最大値が解となる。

```python
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = float("inf")
        max_profit = 0
        for price in prices:
            min_price = min(min_price, price)
            max_profit = max(max_profit, price - min_price)
        return max_profit
```

## step2

`min`,`max`を使うよりもif文を使ったほうが速いという議論があった。
https://github.com/Manato110/LeetCode-arai60/pull/38/changes#r3327916236

実際にベンチマーク(`benchmark.py`、claudeで作成)を実行すると、配列の長さが10^5のときに、

```
step1 (min/max): 6.14 ms/run
step2 (if):      3.34 ms/run
step1/step2 ratio: 1.84x
```

となった。
議論の通り、ifのほうが速いが今回の制約だとあまり大きな差はなかった。

ただ、配列が長くなるかもしれないことと、ifでもそこまで複雑にならないことを考えると、if文のほうが良いかもしれない。

```python
class Solution:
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
```

## step3

```python
class Solution:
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
```
