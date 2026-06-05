# 105. Construct Binary Tree from Preorder and Inorder Traversal

## step1

5分考えて分からなかったので答えを確認

以下は、`preorder`と`inorder`があれば、木が一意に定まる事の説明。

要素数が0,1のときは、木は明らかに一通りしかない。

要素数が2のとき、`preorder[0]`が根になる。
`inorder`の配置によって、もう一つのノードが根の左右どちらに付くかがわかる。
よって、木は一意に定まる。

要素数が3のとき、`preorder[0]`が根になる。
`inorder`における`preorder[0]`の位置を`mid`とする。
`inorder[:mid]`、`preorder[1:mid+1]`は左部分木の要素であり、要素は2個以下。
したがって、左部分木は一意に定まる。
同様に、右部分木も一意に定まる。
ゆえに、要素数が3のとき木は一意に定まる。

同様にして、任意の要素数で`preorder`と`inorder`から木が一意に定まる。

```python
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        if not preorder:
            return None

        root_val = preorder[0]
        root = TreeNode(root_val)

        mid = inorder.index(root_val)

        root.left = self.buildTree(preorder[1 : mid + 1], inorder[:mid])
        root.right = self.buildTree(preorder[mid + 1 :], inorder[mid + 1 :])

        return root
```

## step2

- 辞書を用いると`inorder`から`preoder[0]`を見つける時間を短縮できる
- 位置のみを用いるヘルパー関数をつくると、毎回リストをコピーする必要がなくなり、メモリを節約できる1
  - https://github.com/Manato110/LeetCode-arai60/pull/29/changes
  - https://github.com/h-masder/Arai60/pull/32/changes

```python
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
```

## step3

```python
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
```
