class Solution:
    def countInvertedPyramids(self, grid: list[list[int]]) -> int:
        n=len(grid)# row
        m=len(grid[0])#col
        result=0
        
        for i in range(1,n):
            for j in range(1,m-1):
                if grid[i][j]>0 and grid[i-1][j]>0:
                    grid[i][j]=min(grid[i-1][j-1],grid[i-1][j+1])+1
                    result+=grid[i][j]-1
        return result
    def countPyramids(self, grid: list[list[int]]) -> int:
        original = [row[:] for row in grid]
        result = self.countInvertedPyramids(grid)

        original.reverse()
        result += self.countInvertedPyramids(original)
        return result
        