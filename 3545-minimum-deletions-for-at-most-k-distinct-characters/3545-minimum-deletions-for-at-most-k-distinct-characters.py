class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq={}
        for ch in s:
            freq[ch]=freq.get(ch,0)+1
        arr=sorted(freq.values())
        total=0
        for i in range(len(arr)-k):
            total+=arr[i]
        return total
        