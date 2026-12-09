class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        n=len(matrix) #row
        m=len(matrix[0]) #column
        start=0
        end=n*m-1
        while start<=end:
            mid=(start+end)//2
            if matrix[mid//m][mid%m]>target:
                end=mid-1
            elif matrix[mid//m][mid%m]<target:
                start=mid+1
            else:
                return True
        return False
