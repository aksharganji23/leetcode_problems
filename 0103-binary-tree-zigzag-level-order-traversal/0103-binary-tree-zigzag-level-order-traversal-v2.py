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
        count = 0
        while queue:
            level = []
            for i in range(len(queue)):
                cur = queue.pop(0)
                if cur.left:
                    queue.append(cur.left)
                if cur.right:
                    queue.append(cur.right) 
                level.append(cur.val) 
            
            if count %2 == 1:
                level = level[::-1]
            count+=1
            res.append(level) 
        return res
