# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def sortList(self, head: ListNode | None) -> ListNode | None:
        temp=head
        values=[]
        while temp:
            values.append(temp.val)
            temp=temp.next
        # values=[4,2,1,3]
        values.sort()
        #[1,2,3,4]
        temp=head
        i=0
        while temp:
            temp.val=values[i]
            i+=1
            temp=temp.next
        return head
        