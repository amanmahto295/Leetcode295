class Solution:
    def maximumPrimeDifference(self, nums: List[int]) -> int:
        ans=[]
        n=len(nums)
        for i in range(n):
            prime_num=True
            if nums[i]<2:
                continue
            for j in range(2,int(nums[i]**0.5)+1):
                if nums[i]%j==0:
                    prime_num=False
                    break
            if prime_num:
                ans.append(i)
            prime_num=True
        #ans=[1,3,4]
        return (ans[-1]-ans[0])     