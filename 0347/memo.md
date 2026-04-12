# 347, Top K Frequent Elements

## step1

- 各数字の出現回数を辞書を使ってカウントし、それをソートすれば解けそう。
  - 時間O(n log n), 空間O(n)

- 問題分類的にヒープを使った解答がありそうだが、それは思いつかなかった。

```python
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_to_count = {}
        for n in nums:
            if n not in num_to_count:
                num_to_count[n] = 1
            else:
                num_to_count[n] += 1

        sorted_nums = sorted(num_to_count, key=num_to_count.get, reverse=True)
        return sorted_nums[:k]
```


## step2

- 番号と出現回数のタプルをk個のノードからなる最小ヒープで保持すればいい。 
  - 時間計算量がO(n log k)で済むので、k << n のときに有利。

- カウントの辞書を作る`dict`のサブクラス`collections.Counter`が存在する。
  - https://docs.python.org/3/library/collections.html#counter-objects
  - 以下のような話があるので、今回は自分で実装したものを使う。
    - https://discord.com/channels/1084280443945353267/1235829049511903273/1245555256360697949

- カウントの辞書を作る方法にはいくつかある
  - https://github.com/katataku/leetcode/pull/9#discussion_r1860320969
  - `get`の`default`を設定するのが個人的に分かりやすいと思った。


```python
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_to_count = {}
        for n in nums:
            num_to_count[n] = num_to_count.get(n, 0) + 1

        top_k = []
        for n, freq in num_to_count.items():
            heapq.heappush(top_k, (freq, n))
            if len(top_k) > k:
                heapq.heappop(top_k)

        return [n for _, n in top_k]
```


## step3

- 書いている途中にstep2の解答だと、帰って来るリストが頻度順にならないことに気づいた。
  - LeetCodeでは順不同のようだが、個人的に気持ち悪いので修正。

```python
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_to_count = {}
        for n in nums:
            num_to_count[n] = num_to_count.get(n, 0) + 1

        top_k = []
        for n, freq in num_to_count.items():
            heapq.heappush(top_k, (freq, n))
            if len(top_k) > k:
                heapq.heappop(top_k)

        top_k_sorted = []
        while top_k:
            top_k.append(heapq.heappop(top_k))

        return [n for _, n in reversed(top_k_sorted)]
```
