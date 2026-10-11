class Solution:
    def triangularSum(self, nums: list[int]) -> int:
        total=0
        while len(nums)>1:
            arr=[]
            for i in range(len(nums)-1):
                total=nums[i]+nums[i+1]
                if total>9:
                    total=(total)%10
                arr.append(total)
            nums=arr
        return nums[0]

        