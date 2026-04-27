# 103. Binary Tree Zigzag Level Order Traversal

## step1

- 前回(102)のコードとほぼ同じ
  - 探索方向をあらわすフラグを用意し、追加する際に必要なら反転させる

```python
class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []

        current_level = [root]
        values_by_level = []
        left_to_right = True
        while current_level:
            values = [
                current_level[i].val
                if left_to_right
                else current_level[len(current_level) - 1 - i].val
                for i in range(len(current_level))
            ]
            values_by_level.append(values)
            next_level = []
            for node in current_level:
                if node.left is not None:
                    next_level.append(node.left)
                if node.right is not None:
                    next_level.append(node.right)
            current_level = next_level
            left_to_right = not left_to_right
        return values_by_level
```

## step2

- 順方向、逆方向の構築を一つのリスト内包表記でやったが、if文で別々に構築したほうが良さそう。

```python
class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []

        current_level = [root]
        values_by_level = []
        left_to_right = True
        while current_level:
            if left_to_right:
                values = [node.val for node in current_level]
            else:
                values = [node.val for node in reversed(current_level)]

            values_by_level.append(values)
            next_level = []
            for node in current_level:
                if node.left is not None:
                    next_level.append(node.left)
                if node.right is not None:
                    next_level.append(node.right)
            current_level = next_level
            left_to_right = not left_to_right
        return values_by_level
```

## step3

```python
class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []

        current_level = [root]
        values_by_level = []
        left_to_right = True

        while current_level:
            if left_to_right:
                values = [node.val for node in current_level]
            else:
                values = [node.val for node in reversed(current_level)]

            values_by_level.append(values)
            next_level = []
            for node in current_level:
                if node.left is not None:
                    next_level.append(node.left)
                if node.right is not None:
                    next_level.append(node.right)
            current_level = next_level
            left_to_right = not left_to_right

        return values_by_level
```
