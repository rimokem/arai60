# 111. Minimum Depth of Binary Tree

## step1

- [前回](https://github.com/rimokem/arai60/pull/21)のコードを少し変更するだけで良さそう。
- `node`の子ノードがどちらも`None`だったらreturnする

```python
class Solution:
    def minDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0

        frontier = [root]
        depth = 0
        while frontier:
            depth += 1
            next_frontier = []
            while frontier:
                node = frontier.pop()
                if node.left is None and node.right is None:
                    return depth
                if node.left is not None:
                    next_frontier.append(node.left)
                if node.right is not None:
                    next_frontier.append(node.right)
            frontier = next_frontier
```

## step2

- step1の方針はこれで良さそう

- 普段、再帰は避けているが、前回に引き続き同じようなコードを書くのも微妙なので再帰で書いてみる
- int型と`float("inf")`を比較するのがなんとなく気持ち悪いと思ったので、それをしないで済む解答を参照
  - https://github.com/Manato110/LeetCode-arai60/pull/22/changes
  - 一応`sys.maxsize`を使えば似たようなことはできるが、これも有限の値なので、本当は`int("inf")`が欲しいという気持ちになった


```python
class Solution:
    def minDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        if root.left is None and root.right is None:
            return 1
        if root.left is None:
            return self.minDepth(root.right) + 1
        if root.right is None:
            return self.minDepth(root.left) + 1
        return min(self.minDepth(root.left), self.minDepth(root.right)) + 1
```

## step3

```python
class Solution:
    def minDepth(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        if root.left is None and root.right is None:
            return 1
        if root.left is None:
            return self.minDepth(root.right) + 1
        if root.right is None:
            return self.minDepth(root.left) + 1
        return min(self.minDepth(root.left), self.minDepth(root.right)) + 1
```
