# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def insertionSortList(self, head: ListNode | None) -> ListNode | None:
        temp=head
        values=[]
        while temp:
            values.append(temp.val)
            temp=temp.next
        #values=[4,2,1,3]
        n=len(values)
        key=0
        for i in range(1,n):
            key=values[i]
            j=i-1
            while j>=0 and values[j]>key:
                values[j+1]=values[j]
                j-=1
            values[j+1]=key
        #values=[1,2,3,4]
        i=0
        temp=head
        while temp:
            temp.val=values[i]
            i+=1
            temp=temp.next
        return head
        