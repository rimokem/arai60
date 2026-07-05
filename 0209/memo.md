# 209. Minimum Size Subarray Sum

## step1

ウィンドウの左側を表すポインタと右側を表すポインタを用意し、その中の和が`target`以上になるように動かす。

計算量は O(n)。
n <= 10^5 なのでfor文内の処理が一回あたり平均100nsかかるとして、実行時間は10ms程度。

```python
class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        min_length = float("inf")
        total = 0
        left = 0
        for right in range(len(nums)):
            total += nums[right]
            while total >= target:
                min_length = min(min_length, right - left + 1)
                total -= nums[left]
                left += 1

        if min_length == float("inf"):
            return 0
        return min_length
```

## step2

## step2-1

https://github.com/tom4649/Coding/pull/46/changes

`right`を動かした後に、和が条件を満たす下限になるまで`left`を動かす。
その後、始めて`min_length`を更新する。

手作業のコード化として自然だと感じた。

```python
class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        min_length = float("inf")
        total = 0
        left = 0
        for right in range(len(nums)):
            total += nums[right]
            if total < target:
                continue

            while total - nums[left] >= target:
                total -= nums[left]
                left += 1
            min_length = min(min_length, right - left + 1)

        if min_length == float("inf"):
            return 0
        return min_length
```

## step2-2

累積和と二部探索を用いたO(n log n)の解答。

`nums`の累積和の列を`prefix_sums`とする。
`prefix_sums`は単調増加である。
`left`を固定したとき、`prefix_sums[right] - prefix_sums[left] >= target`となる最小の`right`は二部探索で求められる。
これを任意の`left`に対して行って、最も短いものを選べばよい。

```python
class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        prefix_sums = [0] * (len(nums) + 1)
        for i in range(len(nums)):
            prefix_sums[i + 1] = prefix_sums[i] + nums[i]

        def find_min_right(left: int) -> int:
            lo = left
            hi = len(nums)
            while lo < hi:
                mid = (lo + hi) // 2
                if prefix_sums[mid] - prefix_sums[left] >= target:
                    hi = mid
                else:
                    lo = mid + 1
            right = lo
            return right

        min_length = float("inf")
        for left in range(len(nums)):
            if prefix_sums[-1] - prefix_sums[left] < target:
                break

            right = find_min_right(left)
            min_length = min(min_length, right - left)

        if min_length == float("inf"):
            return 0

        return min_length
```

