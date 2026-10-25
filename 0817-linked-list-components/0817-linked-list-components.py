# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def numComponents(self, head: ListNode | None, nums: list[int]) -> int:
        temp=head
        count=0
        total=0
        while temp!=None:
            if temp.val in nums:
                count+=1
            elif temp.val  not in nums:
                if count>0:
                    total+=1
                    count=0
            temp=temp.next
            if temp==None:
                if count>0:
                    total+=1
        return total

        