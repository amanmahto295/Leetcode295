class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        result=[]
        n=len(nums)
        def backTrack(path):
            if len(path)==n:
                result.append(path[:])
                return 
            for i in range(n):
                if nums[i] not in path:
                    path.append(nums[i])
                    backTrack(path)
                    path.pop()
        backTrack([])
        return result

        