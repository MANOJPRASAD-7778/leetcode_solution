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
        print(r)    

        if k>len(r):
            return ""      
        else:
            return r[k-1]    