# 373. Find K Pairs with Smallest Sums

## step1

- まず思いついたのは、すべてのペアについて調べ、それをk個の要素をもつ最大ヒープにに保存する方法。 
- ただ、各リストについて高々kまで探索すればよい。
- 時間計算量がO(k^2 log k)で、kは10^4までありうるので通る気がしないが一応提出。
  - 案の定TLE

```python
class Solution:
    def kSmallestPairs(
        self, nums1: List[int], nums2: List[int], k: int
    ) -> List[List[int]]:
        kth_smallest_pairs = []
        for i in range(min(k, len(nums1))):
            for j in range(min(k, len(nums2))):
                num1 = nums1[i]
                num2 = nums2[j]
                heapq.heappush_max(kth_smallest_pairs, (num1 + num2, num1, num2))
                if len(kth_smallest_pairs) > k:
                    heapq.heappop_max(kth_smallest_pairs)

        kth_smallest_pairs_descending = []
        while kth_smallest_pairs:
            kth_smallest_pairs_descending.append(heapq.heappop_max(kth_smallest_pairs))

        return [
            [num1, num2] for _, num1, num2 in reversed(kth_smallest_pairs_descending)
        ]
```

その後良い方法が思いつかなかったので、解答を調べた。

- まず(0, 0)は最小
- 次に小さい候補は(0, 1), (1, 0)なのでこれをヒープに加える
- ヒープから最小のものをポップ
- (i, j)が取り出されたら、(i, j + 1), (i + 1, j)をヒープに追加(重複は除く)
- これを繰り返すと、k回で望みのリストが手に入るので、O(k log k)で計算できる。

```python
    def kSmallestPairs(
        self, nums1: List[int], nums2: List[int], k: int
    ) -> List[List[int]]:
        visited = {(0, 0)}
        heap = [(nums1[0] + nums2[0], 0, 0)]
        kth_smallest_pairs = []
        while len(kth_smallest_pairs) < k:
            _, i, j = heapq.heappop(heap)
            kth_smallest_pairs.append([nums1[i], nums2[j]])
            if i + 1 < len(nums1) and (i + 1, j) not in visited:
                heapq.heappush(heap, (nums1[i + 1] + nums2[j], i + 1, j))
                visited.add((i + 1, j))
            if j + 1 < len(nums2) and (i, j + 1) not in visited:
                heapq.heappush(heap, (nums1[i] + nums2[j + 1], i, j + 1))
                visited.add((i, j + 1))

        return kth_smallest_pairs
```

## step2

- ペアがk個なかったときの挙動は考慮したい。
 - k個未満でもあるだけ返すのが個人的には良いと思った。
 - https://discord.com/channels/1084280443945353267/1201211204547383386/1206515949579145216

- 範囲と`visited`の確認は繰り返しがあるため、関数化したい
  - https://discord.com/channels/1084280443945353267/1200089668901937312/1222573940610695341

- ヒープの名前として、`candidates`は分かりやすいと思った。

```python
class Solution:
    def kSmallestPairs(
        self, nums1: List[int], nums2: List[int], k: int
    ) -> List[List[int]]:
        visited = {(0, 0)}
        candidates = [(nums1[0] + nums2[0], 0, 0)]

        def try_push(i: int, j: int) -> None:
            if i < len(nums1) and j < len(nums2) and (i, j) not in visited:
                heapq.heappush(candidates, (nums1[i] + nums2[j], i, j))
                visited.add((i, j))

        kth_smallest_pairs = []
        while len(kth_smallest_pairs) < k:
            _, i, j = heapq.heappop(candidates)
            kth_smallest_pairs.append([nums1[i], nums2[j]])
            try_push(i + 1, j)
            try_push(i, j + 1)
            if i == len(nums1) - 1 and j == len(nums2) - 1:
                break

        return kth_smallest_pairs
```

## step3

```python
class Solution:
    def kSmallestPairs(
        self, nums1: List[int], nums2: List[int], k: int
    ) -> List[List[int]]:
        visited = {(0, 0)}
        candidates = [(nums1[0] + nums2[0], 0, 0)]

        def try_push(i: int, j: int) -> None:
            if i < len(nums1) and j < len(nums2) and (i, j) not in visited:
                heapq.heappush(candidates, (nums1[i] + nums2[j], i, j))
                visited.add((i, j))

        kth_smallest_pairs = []
        while len(kth_smallest_pairs) < k:
            _, i, j = heapq.heappop(candidates)
            kth_smallest_pairs.append([nums1[i], nums2[j]])
            try_push(i + 1, j)
            try_push(i, j + 1)
            if i == len(nums1) - 1 and j == len(nums2) - 1:
                break
        return kth_smallest_pairs
```
