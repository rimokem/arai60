# 560. Subarray Sum Equals K

## step1

`left`と`right`の2つのポインタを動かし、その間の和が、

 - `k`以上ならば、`left`を進める
 - `k`未満ならば、`right`を進める

という解法をまず思いついた。
しかし、これは`nums[i] > 0`が前提のため、今回は不適切。

今回の問題では"連続する"部分列の和を求めればよいので、累積和を用いれば良さそう。

`prefix_sum[i] = sum(nums[:i+1])`となる配列`prefix_sum`を用意する。
`prefix_sum[i] - prefix_sum[j] == k`(`i > j`)のとき、`sum(nums[j+1:i+1]) == k`となる。
よって、`i`までの累積和をキー、その出現回数を値とする辞書を用意して、対応するものがあるか調べればよい。

```python
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_sum_count = defaultdict(int)
        prefix_sum_count[0] = 1

        count = 0
        current_sum = 0
        for num in nums:
            current_sum += num
            count += prefix_sum_count[current_sum - k]
            prefix_sum_count[current_sum] += 1

        return count

```

## step2

- 基本的にstep1の解き方で良さそう

- `prefix_sum_count`を`prefix_sum_to_count`としている人が多かった。
  - 個人的には、`prefix_sum_count`でprefix_sumを数える辞書だと十分に伝わると思った
  - `_to_`が分かりやすさに寄与しないなら、短いほうがよいと思う

- `prefix_sum_count[current_sum] += 1`をforの最初でやる解もあった。
  - このとき、`prefix_sum_count[0] = 1`は不要
  - ただ、`[]`に対する累積和は明示的に宣言した方が分かりやすいし、一回のループの中で`current_sum`が指す値が変わるのは分かりづらいと思ったので、元のまま行く

```python
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_sum_count = defaultdict(int)
        prefix_sum_count[0] = 1

        count = 0
        current_sum = 0
        for num in nums:
            current_sum += num
            count += prefix_sum_count[current_sum - k]
            prefix_sum_count[current_sum] += 1

        return count
```

## step3

```python
class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix_sum_count = defaultdict(int)
        prefix_sum_count[0] = 1

        count = 0
        current_sum = 0
        for num in nums:
            current_sum += num
            count += prefix_sum_count[current_sum - k]
            prefix_sum_count[current_sum] += 1

        return count
```
