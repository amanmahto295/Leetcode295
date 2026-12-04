class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n=len(s)
        l=0
        h=n-1
        while l<=h:
            if s[l]==s[h]:
                return l
            l+=1
            h-=1
        return -1