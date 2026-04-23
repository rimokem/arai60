# 703. Kth Largest Element in a Stream

## step1

- k個の要素を保持する最小ヒープを構成すればよい
  - 最初のヒープの構成にO(nlogn)
  - 追加、削除にO(logk)

- ヒープのライブラリの使い方が分からなかったので調べた。
  - https://docs.python.org/3/library/heapq.html
- 内部的にはリストを使って実装されているらしい。
  - `heap[0]`や`len(heap)`などの記法が使える。
- `heapq.heapify`に"Transform list x into a min-heap, in-place, in linear time."とあった。
  - 文字通りに読めば、長さnのリストに対して、O(n)でヒープを構成できることになる。
  - 後で実装を確認する。

```python
class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.largest_k = nums
        heapq.heapify(self.largest_k)
        while len(self.largest_k) > k:
            heapq.heappop(self.largest_k)

    def add(self, val: int) -> int:
        heapq.heappush(self.largest_k, val)
        if len(self.largest_k) > self.k:
            heapq.heappop(self.largest_k)
        return self.largest_k[0]
```

## step2

`add`を使えば初期化の実装が簡単になるという話があった。
ただ、これはstep1のコードと初期化における計算量が変わっている。

numsの長さをnとする
時間計算量は、

- step1: O(n + (n - k)log n)
- 今回: O(n log k)

nが大きいときは、前者はO(n log n)、後者はO(n log k)となって、後者が有利。
kが大きいときは、前者はO(n)、後者はO(log k)となって、前者が有利。

空間計算量については、

- step1: O(max(n, k)) (もとのリストを破壊しなかった場合)
- 今回: O(k)

nが大きいときは、後者が有利。
kが大きいときは、同じ。

どちらを採用するかは場合によりそうだが、現実で選抜したい数kがnより著しく大きいという状況がいまいち想像できないので、後者を採用する。

```python
class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.largest_k = []
        for num in nums:
            self.add(num)

    def add(self, val: int) -> int:
        heapq.heappush(self.largest_k, val)
        while len(self.largest_k) > self.k:
            heapq.heappop(self.largest_k)
        return self.largest_k[0]
```

## step3

```python
class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.largest_k = []
        for num in nums:
            self.add(num)

    def add(self, val: int) -> int:
        heapq.heappush(self.largest_k, val)
        while len(self.largest_k) > self.k:
            heapq.heappop(self.largest_k)
        return self.largest_k[0]
```