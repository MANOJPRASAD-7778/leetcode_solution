class Solution:
    def findSubarrays(self, nums: list[int]) -> bool:
        return len({nums[i] + nums[i + 1] for i in range(len(nums) - 1)}) < len(nums) - 1