## Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapNodes(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        temp=head
        values=[]
        while temp:
            values.append(temp.val)
            temp=temp.next
        #values=[1,2,3,4,5]
        n=len(values)
        values[k-1],values[n-k]=values[n-k],values[k-1]
        #values=[1,4,3,2,5]
        temp=head
        i=0
        while temp:
            temp.val=values[i]
            i+=1
            temp=temp.next
        return head


        
        