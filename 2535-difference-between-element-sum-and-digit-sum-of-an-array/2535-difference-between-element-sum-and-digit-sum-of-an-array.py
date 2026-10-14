class Solution:
    def differenceOfSum(self, nums: list[int]) -> int:
        total_sum=sum(nums)
        total=0
        n=len(nums)
        for i in range(n):
            while nums[i]>0:
                digit=nums[i]%10
                total+=digit
                nums[i]=nums[i]//10
        return (total_sum-total)