# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def rightSideView(self, root):
         
        if root is None:
            return [] 
        
        queue = [root] 
        res = []

        while queue:
            level = []
            for i in range(len(queue)):
                cur = queue.pop(0)
                if cur.left:
                    queue.append(cur.left)
                if cur.right:
                    queue.append(cur.right) 
                level.append(cur.val) 
            res.append(level[-1]) 
        return res
        
