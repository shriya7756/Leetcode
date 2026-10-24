class Solution:
    def peakValleyDifference(self, nums: list[int]) -> int:
        a=0
        l=len(nums)
        for i in range(1,l-1):
            if nums[i]>nums[i-1] and nums[i]>nums[i+1]:
                a=a+nums[i]
            elif nums[i]<nums[i-1] and nums[i]<nums[i+1]:
                a=a-nums[i]
        return a
