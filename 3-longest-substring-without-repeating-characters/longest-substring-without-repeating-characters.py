class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        low=0
        high=0
        mx=0
        seen=set()
        while(high<len(s)):
            if s[high] not in seen:
                seen.add(s[high])
            else:
                while s[high] in seen:
                    seen.discard(s[low])
                    low+=1
                if s[high] not in seen:
                    seen.add(s[high]) 
            mx=max(mx,(high-low)+1)
            high+=1
        return mx    

