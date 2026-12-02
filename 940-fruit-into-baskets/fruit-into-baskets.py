class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        low=0
        high=0
        f={}
        mx=-1
        while high<len(fruits):
            if fruits[high] not in f:
                f[fruits[high]]=1
            else:
                f[fruits[high]]+=1
            while(len(f)>2):
                f[fruits[low]]-=1
                if f[fruits[low]]==0:
                    del f[fruits[low]]
                low+=1     
            mx=max(mx,(high-low)+1)
            high+=1 
        return mx        

