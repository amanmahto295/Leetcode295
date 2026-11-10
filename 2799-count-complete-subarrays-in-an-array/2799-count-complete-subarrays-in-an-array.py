class Solution:
    def countCompleteSubarrays(self, nums: List[int]) -> int:
        n=len(nums)
        my_set=set()
        
        for i in range(n):
            my_set.add(nums[i])
        
        m=len(my_set)
        count1=0
        for i in range(n):
            count=0
            your_set=set()
            for j in range(i,n):
                if nums[j] not in your_set:
                    your_set.add(nums[j])
                    count+=1
                if count>=m:
                    count1+=1
        return count1



        