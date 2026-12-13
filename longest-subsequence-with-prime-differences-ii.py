class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        M=max(nums)-min(nums)
        s=bytearray([1])*(M+1)
        s[0]=0
        if M>=1:
            s[1]=0
        for i in range(2,int(M**0.5)+1):
            if s[i]:
                s[i*i::i]=bytearray(len(range(i*i,M+1,i)))
        n=len(nums)
        dp=[1]*n
        for i in range(n):
            xi=nums[i]
            best=1
            for j in range(i):
                if s[abs(xi-nums[j])] and dp[j]+1>best:
                    best=dp[j]+1
            dp[i]=best
        return max(dp)
