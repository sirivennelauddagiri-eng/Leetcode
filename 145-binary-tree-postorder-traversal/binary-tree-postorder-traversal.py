# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: TreeNode | None) -> list[int]:
        res = []
        st = [root]
        if root == None:
            return res
        while st:
            curr = st.pop()
            res.append(curr.val)
            if curr.left != None:
                st.append(curr.left)
            if curr.right != None:
                st.append(curr.right)
        return res[::-1]