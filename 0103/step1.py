from typing import Optional, List


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []

        current_level = [root]
        values_by_level = []
        left_to_right = True
        while current_level:
            values = [
                current_level[i].val
                if left_to_right
                else current_level[len(current_level) - 1 - i].val
                for i in range(len(current_level))
            ]
            values_by_level.append(values)
            next_level = []
            for node in current_level:
                if node.left is not None:
                    next_level.append(node.left)
                if node.right is not None:
                    next_level.append(node.right)
            current_level = next_level
            left_to_right = not left_to_right
        return values_by_level
