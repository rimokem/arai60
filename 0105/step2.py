from typing import List, Optional


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        val_to_index = {val: index for index, val in enumerate(inorder)}

        def _build_tree(
            preorder_left: int, inorder_left: int, length: int
        ) -> Optional[TreeNode]:
            if length == 0:
                return None

            root_val = preorder[preorder_left]
            root = TreeNode(root_val)

            root_index = val_to_index[root_val]

            left_length = root_index - inorder_left
            right_length = length - left_length - 1

            root.left = _build_tree(preorder_left + 1, inorder_left, left_length)
            root.right = _build_tree(
                preorder_left + left_length + 1, root_index + 1, right_length
            )

            return root

        return _build_tree(0, 0, len(preorder))
