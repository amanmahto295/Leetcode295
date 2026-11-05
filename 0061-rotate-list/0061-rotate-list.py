# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        temp=head
        values=[]
        while temp:
            values.append(temp.val)
            temp=temp.next
        #values=[1,2,3,4,5]
        n=len(values)
        if n==0:
            return None
        k=k%n
        values[:]=values[n-k:]+values[:n-k]
        temp=head
        i=0
        while temp:
            temp.val=values[i]
            i+=1
            temp=temp.next
        return head
        