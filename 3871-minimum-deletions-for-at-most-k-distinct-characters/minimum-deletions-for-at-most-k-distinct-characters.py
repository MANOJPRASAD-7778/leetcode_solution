class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        f={}
        low=0
        for i in range(len(s)):
            if s[i] not in f:
                f[s[i]]=1
            else:
                f[s[i]]+=1
        mi=float('inf')
        for  ch in s:
            if f[ch]<mi:
                mi=f[ch]
                ans=ch
        count=0        
        while(len(f)>k):
            if ans not in f:
                mi=float('inf')
                for  ch in f:
                    if f[ch]<mi:
                        mi=f[ch]
                        ans=ch
            f[ans]-=1
            count+=1    
            if f[ans]==0:
                del f[ans]
        return count        



        