# 142. Linked List Cycle II

## step1

### step1-1
- setを用いた場合、前回("142. Linked List Cycle")とほぼ同様に実装できる。
  - 時間O(n), 空間O(n)

```python
class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        visted = set()
        node = head
        while node is not None:
            if node in visted:
                return node
            visted.add(node)
            node = node.next
        return None
```
### step1-2

- 問題のFollow upにあるように、空間O(1)の解答を考える。
- おそらく、前回の遅いポインタと速いポインタを使った解答を用いる。
  - ループの長さを`a`、ループの始点の位置を`0`、遅いポインタが`0`についた時の速いポインタの位置を`b`とする。
  - ポインタが一致する位置は、`a-b`
  - ここで、ループの始点に到達するまでに`c`ステップかかるとする。
  - `2c = c + na + b`より`c = na + b`(`n`は自然数)
    - 速いポインタは、遅いポインタの2倍速く進む。
    - 遅いポインタが、始点に来るまでに速いポインタは、
    1. 始点に到達 
    2. `n`周ループする
    3. `b`まで進む
  - 以上より、`(a - b) + c = (a - b) + (na + b) = (n + 1)a`
  - よって、合流してから`c`ステップ後に遅いポインタは始点にいる。
  - 合流後に新しいポインタを作って、`head`から１ずつ動かせば合流した地点が始点。
  - これで空間O(1)
- 関数なしで実装すると、ネストが深くなりそうなので合流するノードを返す関数`get_meeting_node`を作成
- 合流判定後のポインタの名前が思いつかなかったため、`p1`と`p2`を採用
  - 他の人のやり方をstep2で確認する。

```python

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def get_meeting_node(head: Optional[ListNode]) -> Optional[ListNode]:
            fast = head
            slow = head
            while (fast is not None) and (fast.next is not None):
                fast = fast.next.next
                slow = slow.next
                if fast == slow:
                    return slow
            return None

        meeting_node = get_meeting_node(head)
        if meeting_node is None:
            return None

        p1 = head
        p2 = meeting_node
        while p1 != p2:
            p1 = p1.next
            p2 = p2.next
        return p1
```

## step2

- 解法1-1については、これで良さそう

- ネストが深いから関数化するというのはある程度正しそう。
  - 書き換えには他にもいくつか変種がある。
  - https://discord.com/channels/1084280443945353267/1221030192609493053/1225674901445283860
- ポインタの命名は人によって違う    
  - `pointer1, pointer2`
  - `from_start, from_meeting`
  - 流石に`p1`と`p2`は略しすぎだったと思う。
  - `from_*`が意味が分かりやすいと思ったため採用。
- 合流地点の命名
  - 自分は`meeting`を採用したが、`intersection`や`collision`なども存在。
  - 個人的にはポインタが後ろから追いつく状況なので、後2つよりは`meeting`が良いと思う。
- オブジェクトの同一性の確認
  - `==`は同値性の比較。
    - `__eq__`で同値性の定義を変えることができる。
  - `is`は同一性の比較。
    - メモリ上で同じインスタンスを指しているか比較する。
  - 今回の状況は同一性を確認したいので、`is`の方が良さそう。
  - ただ、英語のisは左右対称でないときがあるので、少し気持ち悪い。

```python
  # Definition for singly-linked list.
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def get_meeting_node(head: Optional[ListNode]) -> Optional[ListNode]:
            fast = head
            slow = head
            while (fast is not None) and (fast.next is not None):
                fast = fast.next.next
                slow = slow.next
                if fast is slow:
                    return slow
            return None

        meeting_node = get_meeting_node(head)
        if meeting_node is None:
            return None

        from_start = head
        from_meeting = meeting_node
        while from_start is not from_meeting:
            from_start = from_start.next
            from_meeting = from_meeting.next
        return from_start
```

## step3

- step3で書いているうちに`get_meeting_node`で返す変数が`slow`から`fast`に変わった。
  - 比較して同一のものを返すとき、前後のどちらかは統一すべきだと思う。
  - step2では`fast is slow`で`slow`、`from_start is from_meeting`で`from_start`を返していてちぐはぐだったので、step3のほうが良い。

```python
# Definition for singly-linked list.
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def get_meeting_node(head: Optional[ListNode]) -> Optional[ListNode]:
            fast = head
            slow = head
            while (fast is not None) and (fast.next is not None):
                fast = fast.next.next
                slow = slow.next
                if fast is slow:
                    return fast
            return None

        meeting_node = get_meeting_node(head)
        if meeting_node is None:
            return None

        from_start = head
        from_meeting = meeting_node
        while from_start is not from_meeting:
            from_start = from_start.next
            from_meeting = from_meeting.next
        return from_start
```