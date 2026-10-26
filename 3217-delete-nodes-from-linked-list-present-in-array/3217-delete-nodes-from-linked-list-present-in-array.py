# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def modifiedList(self, nums: List[int], head: Optional[ListNode]) -> Optional[ListNode]:
        values=[]
        temp=head
        nums_set=set(nums)
        while temp!=None:
            if temp.val not in nums_set:
                values.append(temp.val)
            temp=temp.next
        temp=head
        n=len(values)
        for i in range(n):
            temp.val=values[i]
            if i==n-1:
                temp.next=None
                break
            temp=temp.next
        return head