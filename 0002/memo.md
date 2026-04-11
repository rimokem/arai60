# 2. Add Two Numbers

## step1

- `l1`と`l2`を順に見ていって、和を格納すればよい
- 繰り上げを考慮する。

```python
class Solution:
    def addTwoNumbers(
        self, l1: Optional[ListNode], l2: Optional[ListNode]
    ) -> Optional[ListNode]:
        dummy = ListNode()
        sum_node = dummy
        node1 = l1
        node2 = l2
        has_carry = False
        while node1 is not None or node2 is not None:
            value1 = node1.val if node1 is not None else 0
            value2 = node2.val if node2 is not None else 0

            sum_value = value1 + value2 + (1 if has_carry else 0)
            sum_node.next = ListNode(sum_value % 10)
            has_carry = sum_value >= 10

            node1 = node1.next if node1 is not None else None
            node2 = node2.next if node2 is not None else None
            sum_node = sum_node.next

        if has_carry:
            sum_node.next = ListNode(1)

        return dummy.next
```

## step2

- 繰り上げは真偽値がよいと思っていたが、３つ以上の数の和を考えると数値が自然
  - コードも簡潔になる
- ループ条件に`carry != 0`を使っている解答もあるが、個人的には抜けた後に処理した方が意図がわかりやすいと思う。
- `divmod`を使えば、商と余りが同時に得られる。
  - (自分は知らなかったので)可読性が低いかとも思ったが、関数名と変数名から想像できる範囲だと思ったので採用。

```python
    def addTwoNumbers(
        self, l1: Optional[ListNode], l2: Optional[ListNode]
    ) -> Optional[ListNode]:
        dummy = ListNode()
        sum_node = dummy
        node1 = l1
        node2 = l2
        carry = 0
        while node1 is not None or node2 is not None:
            value1 = node1.val if node1 is not None else 0
            value2 = node2.val if node2 is not None else 0

            carry, digit = divmod(value1 + value2 + carry, 10)
            sum_node.next = ListNode(digit)

            node1 = node1.next if node1 is not None else None
            node2 = node2.next if node2 is not None else None
            sum_node = sum_node.next

        if carry != 0:
            sum_node.next = ListNode(carry)

        return dummy.next

```

## step3 


```python
        dummy = ListNode()
        sum_node = dummy
        node1 = l1
        node2 = l2
        carry = 0
        while node1 is not None or node2 is not None:
            value1 = node1.val if node1 is not None else 0
            value2 = node2.val if node2 is not None else 0

            carry, digit = divmod(value1 + value2 + carry, 10)
            sum_node.next = ListNode(digit)

            sum_node = sum_node.next
            node1 = node1.next if node1 is not None else None
            node2 = node2.next if node2 is not None else None

        if carry != 0:
            sum_node.next = ListNode(carry)

        return dummy.next
```
