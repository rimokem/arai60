# 322. Coin Change

## step1

`amount`からコイン一枚分の金額を差し引く。
それぞれの残り金額に対して同様の操作を繰り返し、残り金額が0になったら交換可能。

BFSで探索を行えば、最初に残金が0になった時点での枚数が最小の交換枚数となる。

時間計算量は O(`amount * len(coins)`)で、空間計算量は O(`amount`)

```python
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
```

## step2

DPを使った解法。

`min_coins[i]`を、`i`円をつくるのに必要な硬貨の最低枚数とする。

`i`円が実現可能なのは、`coin`をある硬貨一枚の金額としたときに `i - coin`円 が実現可能なときである。
上記の関係をもとに、`min_coins`を左から順に更新していく。


```python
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
```

## step3

```python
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
```
