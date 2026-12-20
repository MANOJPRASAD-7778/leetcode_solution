class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        su=0
        for i in range(len(nums)):
            mx=nums[i]
            mi=nums[i]
            for j in range(i,len(nums)):
                    if nums[j]>mx:
                        mx=nums[j]
                    if nums[j]<mi:
                        mi=nums[j]  
                    su+=mx-mi
        return su                  


            
        return su            


        