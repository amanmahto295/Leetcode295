class Solution:
    def maxAlternatingSum(self, nums: List[int]) -> int:
        n=len(nums)
        for i in range(n):
            nums[i]=abs(nums[i])
        nums.sort()
        if n==1:
            nums[0]=(nums[0])*(nums[0])
            return nums[0]
        l=0
        r=n-1
        total=0
        count=0
        while count<n:
            total+=nums[r]*nums[r]
            r-=1
            count+=1
            if count<n:
                total-=nums[l]*nums[l]
                l+=1
                count+=1
        return total

        