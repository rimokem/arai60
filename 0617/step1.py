from typing import Optional


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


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
