# 82. Remove Duplicates from Sorted List II

## step1

- `1 -> 2`のとき、`1`は確定で残るが`2`は分からない。
  - 次に`2`が来たら、消す。
    - このとき、`1`の情報が残っていないと次につなげない
  - 次に`3`が来たら、残す。 
- よって、`node, node.next, node.next`の情報は必要。
  - `node`は使われることが確定したノード
- 重複がなければ、`node`を次に進める。
- 重複があれば、一つになるまで削除したのちに、`node.next`を１個先に付け替える。

- 先頭に重複があると、上記だけでは不十分。
- いろいろ考えたが、`head`の先頭に仮のノードを置けば、統一的に処理できる。

```python
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        new_head = ListNode(-1, head)
        node = new_head

        while node.next is not None and node.next.next is not None:
            if node.next.val != node.next.next.val:
                node = node.next
                continue
            
            while node.next.next is not None and node.next.val == node.next.next.val:
                node.next = node.next.next
            node.next = node.next.next

        return new_head.next
```

## step2

- 変数名について
  - 仮置きしたノードについては`new_head`より`dummy`の方が意味が明確。
  - 実際に操作するのは`node.next`なのでこれに`node`と名付けた方が分かりやすい。
    - 確定したノードの名づけは色々あったが、個人的には`tail`が分かりやすかった。
    - `dummy`から`tail`までは完成していることを保証する。

- 重複した値を保存しておけば、その値と同じ値をもつノードを次々削除すればよい。
  - `while`後の`node = node.next`が不要


```python
class solution:
    def deleteduplicates(self, head: optional[listnode]) -> optional[listnode]:
        dummy = ListNode()
        tail = dummy
        node = head

        while node is not None:
            if node.next is None or node.val != node.next.val:
                tail.next = node
                tail = tail.next
                node = node.next
                tail.next = None
            else:
                duplicated_value = node.val
                while node is not None and node.val == duplicated_value:
                    node = node.next

        return dummy.next
```

## step3

```python
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        tail = dummy
        node = head
        while node is not None:
            if node.next is None or node.val != node.next.val:
                tail.next = node
                tail = tail.next
                node = node.next
                tail.next = None
            else:
                duplicated_value = node.val
                while node is not None and node.val == duplicated_value:
                    node = node.next
        return dummy.next
```