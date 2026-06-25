# 33. Search in Rotated Sorted Array

## step1

[153. Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/description/)の手順で、`nums[:k]`と`nums[k:]`がそれぞれ昇順になるようなインデックス`k`を求める。

`target <= nums[-1]`のとき、`target`は存在するなら`nums[k:]`の中に存在する。
`target > nums[-1]`のとき、`target`は存在するなら`nums[:k]`の中に存在する。

`nums[k:]`と`nus[:k]`はそれぞれ昇順なので、`target`と`nums[-1]`の値に応じた範囲で二分探索をすればインデックスを求められる。

二分探索については、

- `i < left`ならば`nums[i] < target`
- `i > right`ならば`nums[i] > target`

が満たされるように探索範囲を狭めていく。
その最中で`nums[mid] == target`となるような`mid`があれば、それが答えになる。
`left > right`となるまでそのような`mid`が見つからなければ、`target`は存在しない。



```python
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def find_min_index(nums: List[int]) -> int:
            left = 0
            right = len(nums) - 1
            while left < right:
                mid = (left + right) // 2
                if nums[mid] > nums[right]:
                    left = mid + 1
                else:
                    right = mid
            return left

        min_index = find_min_index(nums)

        left = 0
        right = len(nums) - 1
        if target <= nums[right]:
            left = min_index
        else:
            right = min_index - 1

        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return -1

```

## step2

`bisect_left`の`key`を変更する解法。

前半の昇順の配列に属する(`nums[0]`以上)ときに`False`、後半の昇順の配列に属するとき`True`とする。
これらを`nums`に付加して順序を考えると、`nums`全体が昇順であるとみなせる。
(`[4 ,5 ,1 ,2 ,3]` -> `[(False, 4), (False, 5), (True, 1), (True, 2), (True, 3)]`)
よって、`(target < nums[0], target)`の位置を二分探索で探せばよい。

`True`と`False`で二分探索して昇順になる範囲を絞り込み、その後数値で二分探索する。


```python
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def key(x: int) -> Tuple[bool, int]:
            return (x < nums[0], x)

        index = bisect_left(nums, key(target), key=key)
        if index < len(nums) and nums[index] == target:
            return index
        else:
            return -1
```

## step3

`bisect_left`の部分を自分で実装

```python
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def key(x: int) -> Tuple[bool, int]:
            return (x < nums[0], x)

        left = 0
        right = len(nums)
        while left < right:
            mid = (left + right) // 2
            if key(nums[mid]) < key(target):
                left = mid + 1
            else:
                right = mid

        if left < len(nums) and nums[left] == target:
            return left
        else:
            return -1
```
