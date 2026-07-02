from typing import Optional, Tuple


class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left, self.right = None, None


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
