# 108. Convert Sorted Array to Binary Search Tree

## step1

- 中央の値を取り出して、その左右それぞれで再帰的に木を構築する

```python
class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        def helper(left: int, right: int) -> Optional[TreeNode]:
            if left > right:
                return None

            mid = (left + right) // 2

            node = TreeNode(nums[mid])
            node.left = helper(left, mid - 1)
            node.right = helper(mid + 1, right)

            return node

        return helper(0, len(nums) - 1)
```

## step2

- 再帰を使わないで実装する
  - https://github.com/Satorien/LeetCode/pull/24/changes
- 思ったよりはシンプルに書けたが、再帰の方が分かりやすいと思った

```python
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
            if mid < right:
                node.right = TreeNode()
                stack.append((node.right, mid + 1, right))
        return root
```

## step3

```python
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
```
