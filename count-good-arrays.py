class Solution:
    def countGoodArrays(self, nums: list[int]) -> int:
        MOD=10**9+7
        n=len(nums)
        for i in range(1,n):
            if nums[i]>nums[i-1]+1:
                nums[i]=nums[i-1]+1
        for i in range(n-2,-1,-1):
            if nums[i]>nums[i+1]+1:
                nums[i]=nums[i+1]+1
        k=60
        a=(1<<k)-1
        b=[(1<<(k*j))-1 for j in range(max(nums)+1)]
        dp=b[nums[0]]//a
        for i in range(1,n):
            dp=((dp<<k)+dp+(dp>>k))&b[nums[i]]
            if i%18==0:
                l=0
                m=0
                while dp:
                    l=l|((dp&a)%MOD)<<m
                    dp>>=k
                    m=m+k
                dp=l
        res=0
        while dp:
            res=res+(dp&a)
            dp>>=k
        return res%MOD
