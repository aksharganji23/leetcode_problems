# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def addTwoNumbers(self, l1, l2):
         res = ListNode(0)
         temp = res 

         c = 0 
         total = 0 

         while l1 or l2:
            
            a = l1.val if l1 else 0 
            b = l2.val if l2 else 0

            total = a + b +c 
            if l1 :
                l1.val = total % 10 
                temp.next = l1 
            elif l2: 
                l2.val = total % 10 
                temp.next = l2 
           



            temp = temp.next 
            c = total // 10 
            
            l1  =l1.next if l1 else l1 
            l2 = l2.next if l2 else l2
         if c:
            temp.next = ListNode(c)
         return res.next
        
