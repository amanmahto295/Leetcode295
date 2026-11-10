# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        temp=head
        my_set=set()
        while temp:
            my_set.add(temp.val)
            temp=temp.next
        my_set=sorted(list(my_set))
        temp=head
        n=len(my_set)
        for i in range(len(my_set)):
            temp.val=my_set[i]
            if i==n-1:
                temp.next=None
                
            temp=temp.next
        return head
        