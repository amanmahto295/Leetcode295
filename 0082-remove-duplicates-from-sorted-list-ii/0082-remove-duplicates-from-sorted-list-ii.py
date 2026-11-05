# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        temp=head
        values=[]
        my_set=set()
        while temp:
            if temp.val in values:
                my_set.add(temp.val)
            
            values.append(temp.val)
            temp=temp.next
            #values=[1,2,3,3,4,4,5]
        #my_set=(3,4)
        arr=[]
        for i in range(len(values)):
            if values[i] not in my_set:
                arr.append(values[i])
        temp=head
        i=0
        n=len(arr)
        if n==0:
            return None
        while temp:
            
            temp.val=arr[i]
            
            i+=1
            if i==n:
                temp.next=None
                break
            temp=temp.next
        return head


        