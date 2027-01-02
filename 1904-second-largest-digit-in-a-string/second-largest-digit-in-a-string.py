class Solution:
    def secondHighest(self, s: str) -> int:
        r=list()
        for i in s:
            if i.isdigit():
                r.append(int(i))
      
        r=list(set(r))
        r.sort(reverse=True)
        print(r)
        
        if len(r)>=2:
            return r[1]    
        else:
            return -1     