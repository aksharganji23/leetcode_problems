# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def zigzagLevelOrder(self, root):
        
        if root is None:
            return [] 
        
        queue = [root] 
        res = []
        reverse = False
        while queue:
            level = []
            for i in range(len(queue)):
                cur = queue.pop(0)
                if cur.left:
                    queue.append(cur.left)
                if cur.right:
                    queue.append(cur.right) 
                level.append(cur.val) 
            
            if reverse:
                level = level[::-1]
            reverse = not reverse 
            res.append(level) 
        return res
