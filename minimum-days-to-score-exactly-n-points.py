class Solution:
    def minDays(self, n: int) -> int:
        a=n
        dp=[10**9]*(n+1)
        dp[0]=0
        x=1
        while x*(x+1)//2<=n:
            v=x*(x+1)//2
            for s in range(v,n+1):
                dp[s]=min(dp[s],dp[s-v]+x+1)
            x=x+1
        return dp[n]-1
