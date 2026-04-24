# 102. Binary Tree Level Order Traversal

## step1

各深さごとに探索する

```python
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []

        current_level = deque([root])
        node_groups = []
        while current_level:
            node_groups.append([node.val for node in current_level])
            next_level = deque()
            for node in current_level:
                if node.left is not None:
                    next_level.append(node.left)
                if node.right is not None:
                    next_level.append(node.right)
            current_level = next_level
        return node_groups
```


## step2

- 再帰を使った解法
  - https://github.com/hayashi-ay/leetcode/pull/32/changes
  - DFSと深さの管理で解いている
  - 自分では思いつかなそう

```python
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        node_groups = []

        def helper(node: Optional[TreeNode], level: int) -> None:
            if node is None:
                return

            if len(node_groups) == level:
                node_groups.append([])

            node_groups[level].append(node.val)
            helper(node.left, level + 1)
            helper(node.right, level + 1)

        helper(root, 0)
        return node_groups
```

## step3

```python
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        node_groups = []

        def helper(node: Optional[TreeNode], level: int) -> None:
            if node is None:
                return

            if len(node_groups) == level:
                node_groups.append([])

            node_groups[level].append(node.val)

            helper(node.left, level + 1)
            helper(node.right, level + 1)

        helper(root, 0)
        return node_groups
```
