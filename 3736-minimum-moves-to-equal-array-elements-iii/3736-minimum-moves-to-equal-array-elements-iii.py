class Solution:
    def minMoves(self, nums: List[int]) -> int:
        n=len(nums)
        max_op=0
        nums.sort()
        for i in range(n):
            max_op+=nums[n-1]-nums[i]
        return max_op
        