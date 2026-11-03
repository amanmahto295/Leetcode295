# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeInBetween(self, list1: ListNode, a: int, b: int, list2: ListNode) -> ListNode:
        head=ListNode(0)
        root=head
        values=[]
        temp1=list1
        i=0
        while i<a:
            values.append(temp1.val)
            temp1=temp1.next
            i+=1
        temp1=list2
        while temp1!=None:
            values.append(temp1.val)
            temp1=temp1.next
        i=0
        temp1=list1
        while temp1!=None:
            if i>b:
                values.append(temp1.val)
            temp1=temp1.next
            i+=1
        i=0
        n=len(values)
        for i in range(n):
            head.next=ListNode(values[i])
            head=head.next
        return root.next
        


            