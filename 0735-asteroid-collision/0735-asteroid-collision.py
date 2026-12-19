
class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        
        arr=[]
        while True:
            arr=[]
            n=len(asteroids)
            i=0
            while i<n:
                if i==n-1:
                    arr.append(asteroids[i])
                    i+=1
                    break
                if asteroids[i]>0 and asteroids[i+1]<0:
                    if abs(asteroids[i])>abs(asteroids[i+1]):
                        arr.append(asteroids[i])
                        i+=2
                    elif abs(asteroids[i])==abs(asteroids[i+1]):
                        i+=2
                    else:
                        arr.append(asteroids[i+1])
                        i+=2
                else:
                    arr.append(asteroids[i])
                    i+=1
            m=len(arr)
            if n==m:
                return arr
            else:
                asteroids=arr


            
        
