from typing import List, Optional


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        if not nums:
            return None

        root = TreeNode()
        stack = [(root, 0, len(nums) - 1)]

        while stack:
            node, left, right = stack.pop()
            mid = (left + right) // 2
            node.val = nums[mid]

            if left < mid:
                node.left = TreeNode()
                stack.append((node.left, left, mid - 1))
            if right > mid:
                node.right = TreeNode()
                stack.append((node.right, mid + 1, right))
        return root
