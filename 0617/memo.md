# 617. Merge Two Binary Trees

## step1

- 再帰を使わずに書こうと考えたが、長くなりそうだったので一回再帰で提出

```python
class Solution:
    def mergeTrees(
        self, root1: Optional[TreeNode], root2: Optional[TreeNode]
    ) -> Optional[TreeNode]:
        if root1 is None and root2 is None:
            return None
        value1 = root1.val if root1 is not None else 0
        value2 = root2.val if root2 is not None else 0
        left1 = root1.left if root1 is not None else None
        left2 = root2.left if root2 is not None else None
        right1 = root1.right if root1 is not None else None
        right2 = root2.right if root2 is not None else None
        return TreeNode(
            value1 + value2,
            self.mergeTrees(left1, left2),
            self.mergeTrees(right1, right2),
        )
```


## step2

- 再帰無しのDFSで書いた
  - 参考: https://github.com/naoto-iwase/leetcode/pull/22/changes#diff-71b591f216a80cf7ef1191bcc4e28df72fa47886531875cc18826914b5870065R11-R12

- 再帰版よりも遅かった
  - よくよく考えると、完成品のノード数をnとしたとき再帰版の関数呼び出しはn回、再帰なしの呼び出しは2n回であり、スタックの操作も考えると再帰版のほうが速そう

```python
class Solution:
    def mergeTrees(
        self, root1: Optional[TreeNode], root2: Optional[TreeNode]
    ) -> Optional[TreeNode]:
        def merge_node(
            node1: Optional[TreeNode], node2: Optional[TreeNode]
        ) -> Optional[TreeNode]:
            if node1 is None and node2 is None:
                return None

            val = 0
            if node1 is not None:
                val += node1.val
            if node2 is not None:
                val += node2.val
            return TreeNode(val)

        root = merge_node(root1, root2)
        if root is None:
            return root

        stack = [(root, root1, root2)]
        while stack:
            node, node1, node2 = stack.pop()
            left1 = node1.left if node1 is not None else None
            left2 = node2.left if node2 is not None else None
            right1 = node1.right if node1 is not None else None
            right2 = node2.right if node2 is not None else None

            node.left = merge_node(left1, left2)
            node.right = merge_node(right1, right2)

            if node.left is not None:
                stack.append((node.left, left1, left2))
            if node.right is not None:
                stack.append((node.right, right1, right2))

        return root
```

## step3

- 再帰版を練習
- step1で同じようなif式が多かったので修正した

```python
class Solution:
    def mergeTrees(
        self, root1: Optional[TreeNode], root2: Optional[TreeNode]
    ) -> Optional[TreeNode]:
        if root1 is None and root2 is None:
            return None

        if root1 is not None:
            value1 = root1.val
            left1 = root1.left
            right1 = root1.right
        else:
            value1 = 0
            left1 = None
            right1 = None

        if root2 is not None:
            value2 = root2.val
            left2 = root2.left
            right2 = root2.right
        else:
            value2 = 0
            left2 = None
            right2 = None

        return TreeNode(
            value1 + value2,
            self.mergeTrees(left1, left2),
            self.mergeTrees(right1, right2),
        )
```
