# 349. Intersection of Two Arrays

## step1

- `nums1`と`nums2`を`set`にして、積集合をとればいい
- 時間計算量はO(n + m)、空間計算量はO(n + m)  (nは`nums1`, mは`nums2`の長さ)

```python
class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        return list(set(nums1) & set(nums2))
```

## step2

- 集合積(`set.intersection(other)`)の実装を確認した。
  - https://github.com/python/cpython/blob/1f36a510a2a16e8ff15572f44090c7db43bb7935/Objects/setobject.c#L1675
- 両方とも集合のときは、短い方をイテレーションして大きい方に対してハッシュ検索を行う。
- `other`が集合でないときは、`other`をイテレーションしてハッシュ探索を行う。
 - `set`が`other`より短いとき、共通要素が`set`のサイズに達した時点でループを早期終了する。

- "片方がとても大きくて、片方がとても小さいときには、大きい方を set にするのは大変じゃないでしょうか"という話があった。
  - https://github.com/katataku/leetcode/pull/12#discussion_r1893968021
- その場合は、小さい方のみを`set`にして共通集合を取れば良さそう。
- 時間計算量はO(n + m)、空間計算量はO(min(n,m))
  - 共通集合をとるのにかかる時間は、step1だとO(min(n,m))で今回はO(max(n,m))
  - ただ、片方が非常に大きいとすると、早期終了する確率も高いと思うので見た目ほどは悪くなさそう。

```python
class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        return list(set(nums1).intersection(nums2))
```

## step3

```python
class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        return list(set(nums1).intersection(nums2))
```
