# 83. Remove Duplicates from Sorted List

## step1

- 各ノードについて、`next`が同じ値を持っていたら削除するのを繰り返せばよい
  - 時間O(n), 空間O(1)

```python
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        node = head

        while node is not None:
            while (node.next is not None) and (node.val == node.next.val):
                node.next = node.next.next
            node = node.next
        return head
```

## step2

いくつか別バージョンのコードを読んだ。
以下のコードが読みやすいと感じた(https://github.com/attractal/leetcode/pull/3/changes)。

```python
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        node = head
        while node is not None and node.next is not None:
            if node.val == node.next.val:
                node.next = node.next.next
            else:
                node = node.next
        return head
```

自分step1のコードは、

1. 現在のノードが`None`でないことを確認。
2. 次のノードが0でないことと値の一致を確認。

という流れだが、上記のコードは、

1. 現在のノードと次のノードが`None`でないことを確認。
2. 値の一致を確認。

という流れになっている。

個人的には、多重ループになっていない後者の方が読みやすいと思う。
ただ、リストに重複が多い場合は重複の分`node is not None`の評価が余計に行われるため、パフォースは前者の方が良さそう。

今回は可読性を優先して、後者を採用する。

## step3

```python
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        node = head

        while (node is not None) and (node.next is not None):
            if node.val == node.next.val:
                node.next = node.next.next
            else:
                node = node.next

        return head
```