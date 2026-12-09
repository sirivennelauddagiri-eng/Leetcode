# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0

        s1 = [root]
        s2 = []
        res = []

        while s1:
            level = []

            while s1:
                node = s1.pop()
                level.append(node.val)

                if node.right:
                    s2.append(node.right)

                if node.left:
                    s2.append(node.left)
            res.append(level)
            s1, s2 = s2, s1

        return len(res)
