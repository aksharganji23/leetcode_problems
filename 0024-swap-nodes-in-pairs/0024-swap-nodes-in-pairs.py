# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def swapPairs(self, head):
        if head is None  or head.next is None:
            return head 
        
        dummy = ListNode(0)
        temp = dummy 
        temp.next = head 
        
        f = head 
        s = f.next 
        while  f and s:

            f.next = s.next 
            s.next = f 
            temp.next = s

            temp = f 
            f = temp.next 
            s = f.next if f else None
        return dummy.next


        
