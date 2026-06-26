# 1011. Capacity To Ship Packages Within D Days

## step1

`days`日以内で荷物を運べる最大積載量の最小値を求める。
最大積載量が0だと運ぶことができず、`sum(weights)`だと1日で運べる。
最大積載量`capacity`のとき`days`日以内で運べるかを判定し、それをもとに二分探索をすればよい。

- `i < left`ならば運びきれない
- `i >= right`ならば運びきれる

として区間を更新していく。

```python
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
```

## step2

- 補助関数の名前は`is_shippable`のほうが適切そう。
- `left`は`max(weights)`とすると、`is_shippalbe`内でのチェックを減らせる。
- `left`、`right`ではなくて、`min_capacity`や`min_capacity`のような意味のある名前をつけるべき。

```python
class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        def is_shippable(capacity: int) -> bool:
            day_count = 1
            total_weight = 0
            for weight in weights:
                if weight + total_weight > capacity:
                    day_count += 1
                    total_weight = 0
                total_weight += weight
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
```
