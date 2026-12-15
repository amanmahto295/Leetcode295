class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        n=len(land)# row
        m=len(land[0])#col
        result = []

        for i in range(n):
            for j in range(m):

                if land[i][j] == 1:

                    if ((i > 0 and land[i-1][j] == 1) or
                        (j > 0 and land[i][j-1] == 1)):
                        continue
                    right = j
                    while right + 1 < m and land[i][right+1] == 1:
                        right += 1
                    bottom = i
                    while bottom + 1 < n and land[bottom+1][j] == 1:
                        bottom += 1
                    result.append([i, j, bottom, right])

        return result

        


                    



        