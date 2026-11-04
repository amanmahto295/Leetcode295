class Solution:
    def minMoves2(self, nums: list[int]) -> int:
        n=len(nums)
        nums.sort()
        total=0
        median=nums[n//2]
        for i in range(n):
            total+=abs(nums[i]-median)
        return total
        