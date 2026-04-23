from typing import Optional


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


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
