# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root):
        def check(node, l, h):
            if not node:
                return True
            if node.val <= l or node.val >= h:
                return False
            return(check(node.left,l,node.val)
                    and check(node.right,node.val,h))
        return check(root,float('-inf'),float('inf'))
        