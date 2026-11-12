class Solution:
    def longestMonotonicSubarray(self, nums: List[int]) -> int:
        n=len(nums)
        maxi=1
        maxi2=0
        length1=1
        length2=1
        if n<=1:
            return n
        for i in range(n-1):
            length1=1
            length2=1
            for j in range(i+1,n):
                if nums[j]>nums[j-1]:
                    length1+=1
                else:
                    length1=1
                    
                if nums[j]<nums[j-1]:
                    length2+=1
                else:
                    length2=1
                    
                maxi=max(length1,length2)
                maxi2=max(maxi,maxi2)
        return maxi2


        