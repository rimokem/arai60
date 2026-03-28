# 0206 Reverse Linked List

## step1

- 線形リストを頭から見ていって、繋ぎ変えれば良さそう。
  - 各ステップで元のリストからノードを取り外して、新しいリストの先頭に付け加えるイメージ。
  - 

```python
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        node = head
        new_head = None
        while node is not None:
            next_node = node.next
            node.next = new_head
            new_head = node
            node = next_node

        return new_head
```

## step2

- 新しいリストの先頭を`new_head`としていたが、`reversed_head`の方が意味が明確だと思う。
  - https://github.com/colorbox/leetcode/pull/22#discussion_r1694239660

- 再帰を用いた解答もある。
  - 空間計算量がO(n)でstep1のO(1)より効率が悪い
  - 関数の呼び出しが多くなるため、速度的にも不利
- ただ、再帰の練習をしたいので、以降は再帰で書いてみる。

- 先頭と末尾を次に渡すのが引継ぎとして自然だと思った。
  - https://discord.com/channels/1084280443945353267/1231966485610758196/1239417493211320382
  - `tail`が`node.next`と等しいことを使うのは、帰ってくる反転したリストに余計な構造がついている気がして、少し気持ち悪く感じた。

```python
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def _reverse_list(
            node: Optional[ListNode],
        ) -> Tuple[Optional[ListNode], Optional[ListNode]]:
            if node is None or node.next is None:
                return node, node

            node_next = node.next
            node.next = None
            reversed_head, reversed_tail = _reverse_list(node_next)

            reversed_tail.next = node
            reversed_tail = reversed_tail.next

            return reversed_head, reversed_tail

        reversed_head, reversed_tail = _reverse_list(head)
        return reversed_head
```

## step3

- 最後の`reversed_tail`は使わないので、`_`とした。

```python
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        def _reverse_list(
            node: Optional[ListNode],
        ) -> Tuple[Optional[ListNode], Optional[ListNode]]:
            if node is None or node.next is None:
                return node, node

            node_next = node.next
            node.next = None
            reversed_head, reversed_tail = _reverse_list(node_next)

            reversed_tail.next = node
            return reversed_head, node

        reversed_head, _ = _reverse_list(head)
        return reversed_head
```