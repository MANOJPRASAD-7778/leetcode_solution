class Solution:
    def mirror(self,n):
        rev=0
        while n!=0:
            rev=rev*10+n%10
            n=n//10
        return rev            
    def findMirrorException(self, nums: list[int]) -> int:
        st = set(nums)
        for i in nums:
            if self.mirror(i) not in st:
                return i
        return -1
    
           

    
        