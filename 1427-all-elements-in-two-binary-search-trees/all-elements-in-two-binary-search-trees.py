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
        def bfs(node,res):
            if not node:
                return None
            bfs(node.left,res)
            res.append(node.val)
            bfs(node.right,res)
        bfs(root1,list1)
        bfs(root2,list2)

        i = 0
        j = 0
        res = []
        while i < len(list1) and j < len(list2):
            if list1[i] < list2[j]:
                res.append(list1[i])
                i += 1
            else:
                res.append(list2[j])
                j += 1
        while i < len(list1):
            res.append(list1[i])
            i += 1

        while j < len(list2):
            res.append(list2[j])
            j += 1
        return res
