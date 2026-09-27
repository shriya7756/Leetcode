class Solution:
    def maxEqualAdjacentPairs(self, nums: list[int]) -> int:
        c={}
        z=0
        for i in range(len(nums)-1):
            a,b=nums[i],nums[i+1]
            if a==b:
                z=z+1
            else:
                p=(min(a,b),max(a,b))
                c[p]=c.get(p,0)+1
        return z+(max(c.values()) if c else 0)
