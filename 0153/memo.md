# 153. Find Minimum in Rotated Sorted Array

## step1

以下の2つの条件を満たすように`left`と`right`を動かす。

- `nums[:left]`は昇順になっている
- `nums[right:]`は昇順になっている

区間を狭めていき、`left == right`(`k`とする)でループを抜ける。
`nums[:k]`と`nums[k:]`は昇順になっているので、`k`が求めるインデックスである。

`mid = (left + right) // 2`として、

- `nums[mid] > nums[right]`ならば、`left = mid + 1`
- それ以外ならば、`right = mid`

で更新すると、区間は短くなって条件は保たれる。

```python
class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1
        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid
        return nums[left]
```

## step2

左側と比較するバージョン。

`left = mid + 1`としたときに`left`が小さい側のブロックに侵入することがあるので、それを各ループの最初で弾いている。
あえて選ぶ理由はなさそう。


```python
class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1
        while left < right:
            if nums[left] < nums[right]:
                return nums[left]

            mid = (left + right) // 2
            if nums[mid] >= nums[left]:
                left = mid + 1
            else:
                right = mid
        return nums[left]
```

## step3

```python
class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1
        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid
        return nums[left]
```
