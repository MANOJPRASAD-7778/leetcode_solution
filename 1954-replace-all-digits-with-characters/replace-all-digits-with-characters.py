class Solution:
    def replaceDigits(self, s: str) -> str:
        r=""
        for i in range(len(s)):
            if i%2==0:
                r+=s[i]
                value=ord(s[i])
            else:
                r+=chr(value+int(s[i])) 
        return r        