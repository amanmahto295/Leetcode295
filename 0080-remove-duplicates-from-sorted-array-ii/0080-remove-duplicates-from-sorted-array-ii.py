class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        n=len(nums)
        
        count=0
        arr=[]
        for i in range(n):
            if nums[i] not in arr:
                arr.append(nums[i])
                count=1
                
            elif nums[i] in arr and count<2:
                arr.append(nums[i])
                count+=1
                
            else:
                pass
        nums[:]=arr
        m=len(nums)
        return m
            
            

        
        

        