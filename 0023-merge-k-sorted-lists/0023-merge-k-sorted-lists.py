# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        n=len(lists)
        values=[]
        for i in range(n):
            temp=lists[i]
            while temp:
                values.append(temp.val)
                temp=temp.next
        values.sort()
        head=ListNode(0)
        root=head
        p=len(values)
        for i in range(p):
            head.next=ListNode(values[i])
            head=head.next
        return root.next



        