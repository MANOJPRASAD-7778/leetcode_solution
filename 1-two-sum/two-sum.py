class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        f={}
        for i in range(len(nums)):
            need=target-nums[i]
            if need in f:
                return [i,f[need]]
            f[nums[i]]=i

        