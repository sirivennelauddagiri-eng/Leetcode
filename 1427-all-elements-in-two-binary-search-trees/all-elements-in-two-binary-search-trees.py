# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getAllElements(self, root1: TreeNode | None, root2: TreeNode | None) -> list[int]:
        list1 = []
        list2 = []

        # Inorder traversal
        def dfs(node, res):
            if not node:
                return

            dfs(node.left, res)
            res.append(node.val)
            dfs(node.right, res)

        dfs(root1, list1)
        dfs(root2, list2)
        res = list1+list2
        res.sort()
        return res