# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def oddEvenList(self, head: ListNode | None) -> ListNode | None:
        temp=head
        values=[]
        if head==None or head.next==None:
            return head
        while temp!=None :
            values.append(temp.val)
            if temp.next==None:
                break
            temp=temp.next.next
        temp=head.next
        while temp!=None :
            values.append(temp.val)
            if temp.next==None:
                break
            temp=temp.next.next
        temp=head
        i=0
        while temp!=None :
            temp.val=values[i]
            temp=temp.next
            i+=1
        return head