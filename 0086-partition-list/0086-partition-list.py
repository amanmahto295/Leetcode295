# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        values=[]
        temp=head
        while temp:
            if temp.val<x:
                values.append(temp.val)
            temp=temp.next
        temp=head
        while temp:
            if temp.val>=x:
                values.append(temp.val)
            temp=temp.next
        temp=head
        i=0
        while temp:
            temp.val=values[i]
            i+=1
            temp=temp.next
        return head
        
