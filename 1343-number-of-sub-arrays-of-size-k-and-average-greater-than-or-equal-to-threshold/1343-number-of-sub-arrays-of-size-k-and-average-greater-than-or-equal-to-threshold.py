class Solution:
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        total=0
        for i in range(k):
            total+=arr[i]
        n=len(arr)
        count=0
        if (total//k)>=threshold:
            count=1
        for i in range(k,n):
            total=total+arr[i]-arr[i-k]
            if (total//k)>=threshold:
                count+=1
        return count
        