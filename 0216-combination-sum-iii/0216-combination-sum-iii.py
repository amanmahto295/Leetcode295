class Solution:
    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        res=[]
        def backTrack(ind,subset,total):
            if total>n :
                return
            if len(subset)==k:
                if total==n:
                    res.append(subset.copy())
                return
            if ind>9:
                return
            
            subset.append(ind)
            backTrack(ind+1,subset,total+ind)
            subset.pop()
            backTrack(ind+1,subset,total)
        backTrack(1,[],0)
        return res
        