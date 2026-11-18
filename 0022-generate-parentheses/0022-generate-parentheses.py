class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        res=[]
        def go(ind,s,total):
            if total<0:
                return
            if ind==2*n:
                if total==0:
                    res.append(s)
                return
            go(ind+1,s+'(',total+1)
            go(ind+1,s+')',total-1)
        go(0,'',0)
        return res
        