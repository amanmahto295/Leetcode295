class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        result=[]
        def backTrack(start,path):
            if len(path)==k:
                result.append(path[:])
                return
            for i in range(start,n+1):
                path.append(i)
                backTrack(i+1,path)
                path.pop()
        backTrack(1,[])
        return result


        