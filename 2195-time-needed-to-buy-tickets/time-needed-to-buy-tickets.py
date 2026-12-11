class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        q=tickets
        t=0
        i=0
        while q[k]!=0:
            
            if i==len(q):
                i=0
            if q[i]>=1:
                q[i]-=1
                i+=1
                t+=1
                if q[k]==0:
                    return t
                if i==len(q):
                    i=0
            if q[i]==0:
                i+=1
                if i==len(q):
                    i=0
        return t            


            



        