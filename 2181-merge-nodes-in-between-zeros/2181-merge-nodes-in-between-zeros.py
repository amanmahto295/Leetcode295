# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeNodes(self, head: ListNode | None) -> ListNode | None:
        temp=head
        values=[]
        while temp:
            values.append(temp.val)
            temp=temp.next
        # values=[0,3,1,0,4,5,2,0]
        n=len(values)
        total=0
        arr=[]
        for i in range(n):
            if values[i]==0:
                if total>0:
                    arr.append(total)
                    total=0
            else:
                total+=values[i]
        # arr=[4,11]
        temp=head
        m=len(arr)
        for i in range(m):
            temp.val=arr[i]
           
            if i==m-1:
                temp.next=None
                break
            temp=temp.next
        return head

