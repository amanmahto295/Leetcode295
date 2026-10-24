# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        temp=head
        length=0
        if head.next==None:
            return None
        while temp!=None:
            length+=1
            temp=temp.next
        temp=head
        values=[]
        index=0
        while temp!=None:
            if index==(length-n):
                pass
            else:
                values.append(temp.val)
            index+=1
            temp=temp.next
        temp=head
        i=0
        while i<=length-2:
            if i==length-2:
                temp.next=None
                temp.val=values[i]
                break
            temp.val=values[i]
            temp=temp.next
            i+=1
        return head


        