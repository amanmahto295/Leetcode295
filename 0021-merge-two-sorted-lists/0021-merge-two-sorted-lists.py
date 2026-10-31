# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        head=ListNode(0)
        root=head
        temp1=list1
        temp2=list2
        values=[]
        while temp1:
            values.append(temp1.val)
            temp1=temp1.next
        while temp2:
            values.append(temp2.val)
            temp2=temp2.next
        values=sorted(values)
        i=0
        n=len(values)
        while i<n:
            head.next=ListNode(values[i])
            i+=1
            head=head.next
        return root.next



        