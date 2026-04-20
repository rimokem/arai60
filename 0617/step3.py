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
