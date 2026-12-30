class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        f={}
        for i in arr:
            if i not in f:
                f[i]=1
            else:
                f[i]+=1
        r=[]
        for key,value in f.items():
            if value==1:
                r.append(key)  

        if k>len(r):
            return ""      
        return r[k-1]    