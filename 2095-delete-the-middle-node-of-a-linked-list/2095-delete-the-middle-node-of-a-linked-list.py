# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        n=0
        temp=head
        while temp !=None:
            n+=1
            temp=temp.next
        temp=head
        if n<2:
            return None
        for i in range(n):
            if temp.next:
                if i==n//2-1:
                    temp.next=temp.next.next
                    break
            temp=temp.next
        return head
                
        
        