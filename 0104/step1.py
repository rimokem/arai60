from collections import deque
from typing import Optional


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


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
