# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: ListNode | None, left: int, right: int) -> ListNode | None:
        temp=head
        values=[]
        i=1
        while temp!=None:
            if i>=left and i<=right:
                values.append(temp.val)
            temp=temp.next
            i+=1
        # values=[2,3,4]
        values=values[::-1]
        # values=[4,3,2]
        temp=head
        i=1
        j=0
        while temp!=None:
            if i>=left and i<=right:
                temp.val=values[j]
                j+=1
            i+=1
            temp=temp.next
        return head


        
        