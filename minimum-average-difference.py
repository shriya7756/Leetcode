class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        t=sum(nums)
        dd=[]
        l=0
        for i in range(n):
            l+=nums[i]
            r=t-l
            L=l//(i+1)
            if i==n-1:
                R=0
            else:
                R=r//(n-i-1)
            d=abs(L-R)
            dd.append(d)
        return dd.index(min(dd))
