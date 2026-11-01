class Solution:
    def reverse(self, x: int) -> int:
        s=''
        if x==0:
            return 0
        n=abs(x)
        while n!=0:
            digit=n%10
            s+=str(digit)
            n=n//10
        n=int(s)
        if n > 2**31 - 1 or n < -(2**31):
            return 0
        if x<0:
            return -n
        else:
            return n
        
        