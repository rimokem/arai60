# 300. Longest Increasing Subsequence

## step1

「i番目の要素を末尾とする最大の部分列の長さ」を保持する配列`A`用意する。
`j < i` かつ `nums[j] < nums[i]`を満たす`j`の中で、最大の`A[j]`を取り、それに1を足したものを`A[i]`とする。


```python
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        length = len(nums)
        subsequence_lengths = [1] * length

        for i in range(length):
            for j in range(i):
                if nums[i] > nums[j]:
                    subsequence_lengths[i] = max(
                        subsequence_lengths[i], subsequence_lengths[j] + 1
                    )

        return max(subsequence_lengths)
```

## step2

時間計算量をO(n log n)にできる。
https://github.com/Manato110/LeetCode-arai60/pull/32/changes

「長さ`k+1`の部分列を作れるときの、末尾要素の最小値」を`tails[k]`とする。
`tails`は単調増加列である。

`nums`を左から走査し、各`num`について`tails`の中で`num`以上になる最初の位置を二部探索で見つけ、`num`で置き換える。
末尾を超える位置なら追加する。
これを繰り返すと`tails`の長さが答えとなる。

### 考えたこと

今回の問題は、

1. 部分列の長さ
2. その部分列の末尾の数が何か

の2つの情報があれば解ける。

step1では後者を、step2では前者を配列のインデックスとしている。
前者を選ぶと、配列の性質が良くなる(単調増加)ので効率よく解ける。

```python
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        tails = []

        for num in nums:
            i = bisect_left(tails, num)
            if i == len(tails):
                tails.append(num)
            else:
                tails[i] = num

        return len(tails)
```

## step3

```python
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        tails = []

        for num in nums:
            i = bisect_left(tails, num)
            if i == len(tails):
                tails.append(num)
            else:
                tails[i] = num

        return len(tails)
```
