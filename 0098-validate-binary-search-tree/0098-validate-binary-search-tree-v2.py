# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isValidBST(self, root):

        def helper(root , low , up):

            if root is None:
                return True    
            if not (low < root.val < up):
                return False 
            return   helper(root.left,low ,root.val) and  helper(root.right,root.val,up)


        
        return helper(root,float('-inf') , float('inf'))
        
