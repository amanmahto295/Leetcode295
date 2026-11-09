class Solution:
    def countDigitOccurrences(self, nums: list[int], digit: int) -> int:
        n=len(nums)
        count=0
        for i in range(n):
            digits=0
            while nums[i]>0:
                digits=nums[i]%10
                if digits==digit:
                    count+=1
                nums[i]=nums[i]//10
        return count