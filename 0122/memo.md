# 122. Best Time to Buy and Sell Stock II

## step1

価格変動のうち、増加する差分のみを選択して足し合わせればよい。

```python
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        for i in range(1, len(prices)):
            diff = prices[i] - prices[i - 1]
            if diff > 0:
                profit += diff
        return profit
```

## step2

DPでの解法を参考にする。
https://github.com/h-masder/Arai60/pull/41/changes
https://github.com/Manato110/LeetCode-arai60/pull/39/changes


それぞれの日で、

- 株を持っているときの最大利益
- 株を持っていないときの最大利益

を保持する。
i日に株を持っているのは、

- i-1日に株を持っていて、そのまま保持
- i-1日に株を持っていないで、i日に`prices[i]`払って購入

のどちらかである。
同様に、i日に株を持っていないのは、

- i-1日に株を持っていないで、そのまま
- i-1日に株を持っていて、i日に`prices[i]`で売却

のどちらかである。
よって、

```python
hold[i] = max(hold[i-1], cash[i-1] - prices[i])
cash[i] = max(cash[i-1], hold[i-1] + prices[i])
```

という関係が成り立つ。
最終日に株を持っていても持ち腐れなので、`cash[-1]`が解となる。


```python
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        days = len(prices)
        hold = [0] * days
        cash = [0] * days

        hold[0] = -prices[0]

        for i in range(1, days):
            hold[i] = max(hold[i - 1], cash[i - 1] - prices[i])
            cash[i] = max(cash[i - 1], hold[i - 1] + prices[i])

        return cash[days - 1]
```

## step3

- `prices`が空のときの処理を追加
- `cash[0]`の値を明示

```python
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
```
