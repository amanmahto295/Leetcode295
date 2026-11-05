class Solution:
    def findTheDistanceValue(self, arr1: list[int], arr2: list[int], d: int) -> int:
        n=len(arr1)
        count=0
        m=len(arr2)
        for i in range(n):
            for j in range(m):
                if abs(arr1[i]-arr2[j])<=d:
                    break
                if j==m-1:
                    if abs(arr1[i]-arr2[j])>d:
                        count+=1
        return count

        