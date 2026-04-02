# 1. Two Sum

## step1

- 一方の値が決まれば、もう片方の値は一意に定まる
- 数とそのインデックスを辞書に保存しておいて、対応する数が存在すればそれを返せばよい。
- 辞書のアクセスはO(1)なので、全体でO(n)

```python
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_to_index = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in num_to_index:
                return [num_to_index[complement], i]
            num_to_index[num] = i
        return []
```

## step2

- ペアが無かったときに`[]`を返すようにしたが、あまり良くなかったかもしれない。
  - 任意の長さのリストを返すなら`[]`を返すのが自然。
  - 今回は2つという固定長が期待されるので、それが無理なら例外として処理した方が自然な気がする。
  - 自分が一から関数を書くなら、返り値の型は`Tuple[int, int]`にしている。
- `ValueError`を返すようにする。
  - https://github.com/takumihara/leetcode/pull/1#discussion_r1806764103
  - https://github.com/dorxyxki/arai60/pull/11#discussion_r2857877693

```python
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_to_index = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in num_to_index:
                return [num_to_index[complement], i]
            num_to_index[num] = i
        raise ValueError("No pair found that sums to target")
```

## step3

```python
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_to_index = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in num_to_index:
                return [num_to_index[complement], i]
            num_to_index[num] = i
        raise ValueError("No pair found that sums to target")
```
