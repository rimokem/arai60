# 112. Path Sum

## step1

DFSで実装

```python
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        if root is None:
            return False

        stack = [(root, 0)]
        while stack:
            node, current_sum = stack.pop()
            current_sum += node.val
            if node.left is None and node.right is None:
                if current_sum == targetSum:
                    return True
                continue

            if node.left is not None:
                stack.append((node.left, current_sum))
            if node.right is not None:
                stack.append((node.right, current_sum))

        return False
```

## step2

- 再帰で実装
  - https://github.com/kitano-kazuki/leetcode/pull/25/changes

```python
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        if root is None:
            return False
        if root.left is None and root.right is None:
            return root.val == targetSum
        next_targetSum = targetSum - root.val
        return self.hasPathSum(root.left, next_targetSum) or self.hasPathSum(
            root.right, next_targetSum
        )
```

## step3

```python
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        if root is None:
            return False
        if root.left is None and root.right is None:
            return root.val == targetSum
        next_targetSum = targetSum - root.val
        return self.hasPathSum(root.left, next_targetSum) or self.hasPathSum(
            root.right, next_targetSum
        )
```
