# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        temp=head
        values=[]
        while temp:
            values.append(temp.val)
            temp=temp.next
        #values=[5,4,2,1]
        n=len(values)
        l=0
        r=n-1
        maxi=0
        while l<=(n/2-1):
            total=0
            total=values[l]+values[n-1-l]
            maxi=max(maxi,total)
            l+=1
            r-=1
        return maxi


        