# 104. Maximum Depth of Binary Tree

## step1

- DFSかBFSで求めればよい
- BFSなら`max_depth`を保持しなくても、最後に取り出したノードの深さが最大の深さとなる

```python
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0

        candidates = deque([(root, 1)])
        while candidates:
            node, depth = candidates.popleft()
            if node.left is not None:
                candidates.append((node.left, depth + 1))
            if node.right is not None:
                candidates.append((node.right, depth + 1))
        return depth
```

## step2

- 階層ごとに処理していく方針
  - https://github.com/plushn/SWE-Arai60/pull/21/changes#r259750270
  - https://discord.com/channels/1084280443945353267/1201211204547383386/1219179255615717399
  - タプルを使わなくてよいので分かりやすく、パフォーマンスも良さそう

```python
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0

        frontier = [root]
        depth = 0
        while frontier:
            depth += 1
            next_frontier = []
            while frontier:
                node = frontier.pop()
                if node.left is not None:
                    next_frontier.append(node.left)
                if node.right is not None:
                    next_frontier.append(node.right)
            frontier = next_frontier

        return depth
```

## step3

```python
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0

        frontier = [root]
        depth = 0
        while frontier:
            depth += 1
            next_frontier = []
            while frontier:
                node = frontier.pop()
                if node.left is not None:
                    next_frontier.append(node.left)
                if node.right is not None:
                    next_frontier.append(node.right)
            frontier = next_frontier

        return depth
```
