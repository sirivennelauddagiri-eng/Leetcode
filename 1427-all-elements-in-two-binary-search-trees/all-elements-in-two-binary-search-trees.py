# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def getAllElements(self, root1: TreeNode | None, root2: TreeNode | None) -> list[int]:
        res1 = []
        res2 = []
        def dfs1(node):
            if not node:
                return None

            res1.append(node.val)
            dfs1(node.left)
            dfs1(node.right)
        def dfs2(node):
            if not node:
                return None
            res2.append(node.val)
            dfs2(node.left)
            dfs2(node.right)
        dfs1(root1)
        dfs2(root2)

        res = res1+res2
        res.sort()
        return res


        
        