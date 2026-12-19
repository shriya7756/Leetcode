class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        t=0.0
        for i in range(len(nums)):
            mx=mn=nums[i]
            for j in range(i,len(nums)):
                if nums[j]>mx:
                    mx=nums[j]
                if nums[j]<mn:
                    mn=nums[j]
                t=t+mx/mn
        return t
