class Solution:
    def divideArray(self, nums: List[int], k: int) -> List[List[int]]:
        n=len(nums)
        nums.sort()
        arr=[]
        ans=[]
        for i in range(n):
            if len(ans)<3:
                ans.append(nums[i])
                if i==n-1:
                    if ans[2]-ans[0]>k:
                        return []
                    arr.append(ans)

            else:
                if ans[2]-ans[0]>k:
                    return []
                
                arr.append(ans)
                ans=[]
                ans.append(nums[i])
        return arr
        