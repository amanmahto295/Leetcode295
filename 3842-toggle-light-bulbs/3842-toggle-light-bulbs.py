class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        freq={}
        for num in bulbs:
            freq[num]=freq.get(num,0)+1
        count=0
        arr=[]
        for num,count in freq.items():
            if count%2!=0:
                arr.append(num)
        arr.sort()
        return arr
        