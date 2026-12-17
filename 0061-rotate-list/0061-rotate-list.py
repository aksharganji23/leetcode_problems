# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if head is None:
            return head
        temp=head
        count=1
        while temp.next is not None:
            temp=temp.next
            count+=1
        temp.next=head
        k%=count
        for i in range(count-k):
            temp=temp.next
        t = temp.next
        temp.next=None
        return t
