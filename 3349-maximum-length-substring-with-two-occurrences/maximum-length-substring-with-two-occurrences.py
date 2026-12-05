class Solution:
    def maximumLengthSubstring(self, s: str) -> int:
        low=0
        high=0
        f={}
        mx=0
        while high<len(s):
            if s[high] not in f:
                f[s[high]]=1
            else:
                f[s[high]]+=1
            while f[s[high]]>2:
                f[s[low]]-=1
                if f[s[low]]==0:
                    del f[s[low]]
                low+=1
            mx=max((high-low)+1,mx)   
            high+=1
        return mx           
