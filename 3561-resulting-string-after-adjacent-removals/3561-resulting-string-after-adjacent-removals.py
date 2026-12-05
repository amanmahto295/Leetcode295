class Solution:
    def resultingString(self, s: str) -> str:
        n=len(s)
        stack=[]
        while n>0:
            
            for i in range(n):
                if len(stack)==0:
                    stack.append(s[i])
                else:
                    d=abs(ord(s[i])-ord(stack[-1]))
                    if d==1 or d==25:
                        stack.pop()
                    else:
                        stack.append(s[i])
            m=len(stack)
            if n==m:
                return "".join(stack)
            else:
                s=stack
                n=len(s)
                stack=[]
        return ""
        