# 35. Search Insert Position

## step1

二分探索を書くのが苦手なので、しっかり考える。

半開区間 `[left, right)` を未分類の領域とする。
ループで、

- `i < left` なる全インデックスについて、 `nums[i] < target`
- `i >= right` なる全インデックスについて、 `nums[i] >= target`

という条件が満たされるように`left`や`right`を更新する。

`mid = (left + right) // 2`とすると、`left <= mid < right`が成り立つ。
よって、

- `nums[mid] < target`のときは、`left = mid + 1`
- `nums[mid] >= target`のときは、`right = mid`

と更新すれば、上記の条件は満たされつつ、未分類区間は狭まる。

ループ条件`left < right`が偽になるのは、`left == right`のときである。
これを`k`とすると、

- `i < k`ならば、`nums[i] < target`
- `i >= k`ならば、`nums[i] >= target`

が成り立つ。
よって、`k`が求め位置である。

```python
class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums)
        while left < right:
            mid = (left + right) // 2
            if nums[mid] < target:
                left = mid + 1
            else:
                right = mid
        return left
```

## step2

閉空間で考えてみる。

はじめて`nums[i] >= target`となるインデックス`i`を求める。
一番右の値が`target`以下のときはそのような`i`は存在しないので例外として処理する。

`left <= i <= right`を満たすように`left`と`right`を更新する。
`mid = (left + right) // 2`とすると、`left <= mid < right`が成り立つ。
よって、`left = mid + 1`、`right = mid`で更新すると範囲は狭まっていく。

いずれ`left == right`となるので、これが求める`i`となる。


```python
class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        if nums[right] < target:
            return right + 1

        while left < right:
            mid = (left + right) // 2
            if nums[mid] < target:
                left = mid + 1
            else:
                right = mid
        return left
```
