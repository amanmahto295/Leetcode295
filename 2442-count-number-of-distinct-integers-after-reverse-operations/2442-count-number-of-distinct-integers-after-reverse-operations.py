class Solution:
    def countDistinctIntegers(self, nums: list[int]) -> int:
        n=len(nums)
        ans=[]
        for i in range(n):
            s=str(nums[i])
            s=s[::-1]
            s=int(s)
            nums.append(s)
        nums=set(nums)
        return len(nums)
        