# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def nodesBetweenCriticalPoints(self, head: ListNode | None) -> list[int]:
        temp=head
        values=[]
        while temp:
            values.append(temp.val)
            temp=temp.next
        #values=[5,3,1,2,5,1,2]
        n=len(values)
        if n<3:
            return ([-1,-1])
        arr=[]
        for i in range(1,n-1):
            if values[i]>values[i+1] and values[i]>values[i-1]:
                arr.append(i)
            elif values[i]<values[i+1] and values[i]<values[i-1]:
                arr.append(i)
        #arr=[2,4,5]
        m=len(arr)
        if m<2:
            return ([-1,-1])
        
        mini=float("inf")
        x=0
        for i in range(m-1):
            
            x=arr[i+1]-arr[i]
                
            if x<mini:
                mini=x
        maxi=arr[m-1]-arr[0]
        return ([mini,maxi])
            
        
