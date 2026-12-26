class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        f={}
        for i in bulbs:

            if i not in f:
                f[i]=1
            else:
                del f[i] 
        r=list(f.keys()) 
        r.sort()
        return r
     