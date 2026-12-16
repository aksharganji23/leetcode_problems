# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeElements(self, head, key):
        res  = ListNode()
        t = res 
        res.next= head

        c = head 
        while c:
            if c.val == key:
                while c and c.val == key:
                    c = c.next 
                t.next = c 
            if c and t:
                t = t.next 
                c = c.next  
        return res.next

        
