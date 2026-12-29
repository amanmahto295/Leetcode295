# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNodes(self, head: ListNode | None) -> ListNode | None:
        values=[]
        temp=head
        while temp!=None:
            values.append(temp.val)
            temp=temp.next
        stack=[]# values[5,2,13,3,8]
        n=len(values)
        maxi=values[n-1]#8
        stack.append(maxi)#stack=[8]
        for i in range(n-2,-1,-1):
            if values[i]>=maxi:
                maxi=values[i]
                stack.append(values[i])
        #stack=[8,13]
        stack=stack[::-1]
        m=len(stack)
        temp=head
        j=0
        while temp!=None:
            temp.val=stack[j]
            if j==m-1:
                temp.next=None
                break
            temp=temp.next
            j+=1
        return head
            


        