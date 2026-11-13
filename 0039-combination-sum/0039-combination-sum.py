class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        n=len(candidates)
        result=[]
        total=0
        def backTrack(ind,subsets,total):
            if total>target:
                return
            elif total==target:
                result.append(subsets.copy())
                return
            if ind>=n:
                return 
            subsets.append(candidates[ind])
            total+=candidates[ind]
            backTrack(ind,subsets,total)
            e=subsets.pop()
            total-=e
            backTrack(ind+1,subsets,total)
        backTrack(0,[],0)
        return result
        