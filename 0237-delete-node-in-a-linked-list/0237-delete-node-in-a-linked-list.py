# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def deleteNode(self, node):
        """
        :type node: ListNode
        :rtype: void Do not return anything, modify node in-place instead.
        """
        temp=node
        values=[]
        while temp!=None:
            if temp!=node:
                values.append(temp.val)
            temp=temp.next
            # values=[4,1,9]
        temp=node
        n=len(values)
        for i in range(n):
            temp.val=values[i]
            if i==n-1:
                temp.next=None
            temp=temp.next
        

        

        
        