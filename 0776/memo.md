# 847 Split BST (LintCode)

## step1

一つの木を`v`以下の要素からなる「小さい木」と、`v`より大きい要素からなる「大きい木」に分割する。

`root.val <= v`のとき、`root`とその左の部分木は「小さい木」に入ることが確定する。
`root`の右の部分木が条件を満たすように`less_or_equal`と`greater`の2つの木に分割できたとする。
`root.right`に`less_or_equal`をぶら下げたものが、求める「小さい木」であり、`greater`は「大きい木」である。

`root.val > v`のときも同様に考えられる。
この手順を再帰的に行うことで、木を分割できる。

上記の手順で`root.val <= v`のときは、左側の部分木については探索しない。
よって、それぞれの木のノード数は別途数える必要がある。

```python
class Solution:
    def split_b_s_t(self, root: TreeNode, v: int) -> TreeNode:
        def split_subtree(
            node: Optional[TreeNode],
        ) -> Tuple[Optional[TreeNode], Optional[TreeNode]]:
            if node is None:
                return None, None

            if node.val <= v:
                less_or_equal, greater = split_subtree(node.right)
                node.right = less_or_equal
                return node, greater
            else:
                less_or_equal, greater = split_subtree(node.left)
                node.left = greater
                return less_or_equal, node

        def count(node: Optional[TreeNode]) -> int:
            if node is None:
                return 0
            return 1 + count(node.left) + count(node.right)

        less_or_equal, greater = split_subtree(root)

        if count(less_or_equal) > count(greater):
            return less_or_equal
        else:
            return greater
```

## step2

それぞれの木の名前は`smaller, larger`の方がわかりやすそう。

ループでの解法。
step1と同じ順でノードを訪問し、その値に応じて左(右)部分木を割り振っていく。


```python
class Solution:
    def split_b_s_t(self, root: TreeNode, v: int) -> TreeNode:
        smaller_dummy = TreeNode(0)
        larger_dummy = TreeNode(0)

        smaller_tail = smaller_dummy
        larger_tail = larger_dummy

        node = root
        while node is not None:
            if node.val <= v:
                smaller_tail.right = node
                smaller_tail = node
                node = node.right
                smaller_tail.right = None
            else:
                larger_tail.left = node
                larger_tail = node
                node = node.left
                larger_tail.left = None

        smaller_root = smaller_dummy.right
        larger_root = larger_dummy.left

        def count_nodes(node: Optional[TreeNode]) -> int:
            if node is None:
                return 0

            count = 0
            nodes_to_visit = [node]
            while nodes_to_visit:
                node = nodes_to_visit.pop()
                count += 1
                if node.left is not None:
                    nodes_to_visit.append(node.left)
                if node.right is not None:
                    nodes_to_visit.append(node.right)
            return count

        if count_nodes(smaller_root) > count_nodes(larger_root):
            return smaller_root
        else:
            return larger_root
```
