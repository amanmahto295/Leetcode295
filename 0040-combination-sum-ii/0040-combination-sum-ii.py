class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        res=[]
        candidates.sort()
        def solve(ind,stack,total):
            if total==0:
                res.append(stack[:])
                return
            if total<0:
                return
            if ind>=len(candidates):
                return
            for i in range(ind,len(candidates)):
                if i>ind and candidates[i]==candidates[i-1]:
                    continue
                stack.append(candidates[i])
                solve(i+1,stack,total-candidates[i])
                stack.pop()
        solve(0,[],target)
        return res
            
        