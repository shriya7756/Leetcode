class Solution:
    def maxProduct(self, nums):
        if not nums:
            return 0
        n=len(nums)
        pre=0
        su=0
        best=nums[0]
        for i in range(n):
            if pre==0:
                pre=1
            if su==0:
                su=1
            pre=pre*nums[i]
            su=su*nums[n-i-1]
            best=max(best,pre,su)
        return best
