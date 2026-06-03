# 98. Validate Binary Search Tree

## step1

- 再帰を使った解法
- 左側の木の上限と右側のノードの下限を現在のノードの値に更新する

```python
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def _helper(node: Optional[TreeNode], low: float, high: float) -> bool:
            if node is None:
                return True
            if not (low < node.val < high):
                return False

            if not _helper(node.left, low, node.val):
                return False
            return _helper(node.right, node.val, high)

        return _helper(root, float("-inf"), float("inf"))
```

## step2

- 再帰を使わない解答を参考にした
  - https://github.com/h-masder/Arai60/pull/31/changes#diff-f0cc16723b94db1c198faa44635c280381a359a80ce0d8dc401be849d2f1f757R27
- 各ノードについて、左の木→自分→右の木の順で回るのを再帰的に繰り返すとBSTは昇順になる

```python
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if root is None:
            return True

        node_and_visited = [(root, False)]
        previous_value = None

        while node_and_visited:
            node, visited = node_and_visited.pop()
            if visited:
                if previous_value is not None and node.val <= previous_value:
                    return False
                previous_value = node.val
                continue
            if node.right is not None:
                node_and_visited.append((node.right, False))
            node_and_visited.append((node, True))
            if node.left is not None:
                node_and_visited.append((node.left, False))

        return True
```

## step3

- `previous_value`の初期値を負の無限大にした

```python
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if root is None:
            return True

        node_and_visited = [(root, False)]
        previous_value = -float("inf")
        while node_and_visited:
            node, visited = node_and_visited.pop()
            if visited:
                if node.val <= previous_value:
                    return False
                previous_value = node.val
                continue
            if node.right is not None:
                node_and_visited.append((node.right, False))
            node_and_visited.append((node, True))
            if node.left is not None:
                node_and_visited.append((node.left, False))

        return True
```
