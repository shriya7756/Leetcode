class Solution:
    def maxSubarray(self, nums: List[int]) -> int:
        c=nums
        f=[0]*501
        p=[0]*1001
        l=0
        ans=0
        def existing(x):
            if p[x]>0:
                return True
            for y in range(1,501-x):
                if f[y]>0 and f[x+y]>0:
                    return True
            return False
        def add(x):
            for y in range(1,501):
                p[x+y]+=f[y]
            f[x]+=1
        def remove(x):
            for y in range(1,501):
                c=f[y]-(1 if y==x else 0)
                p[x+y]-=c
            f[x]-=1
        for r in range(len(nums)):
            x=nums[r]
            while existing(x):
                remove(nums[l])
                l+=1
            add(x)
            ans=max(ans,r-l+1)
        return ans
