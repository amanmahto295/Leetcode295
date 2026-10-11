class Solution:
    def sortVowels(self, s: str) -> str:

        t="aeiouAEIOU"
        n=len(s)
        b=""
        for i in range(n):
            if s[i] in t:
                b+=s[i]
        l=0
        b=sorted(b)
        r=""
        for i in range(n):
            if s[i] in t:
                r+=b[l]
                l+=1
            else:
                r+=s[i]
        return r
        