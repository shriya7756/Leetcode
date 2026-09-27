class Solution:
    def maxEarnings(self, meetings: list[list[int]]) -> int:
        meetings.sort(key=lambda x:x[1])
        n=len(meetings)
        dp=[0]*n
        best=[0]*n
        end=[x[1] for x in meetings]
        import bisect
        ans=0
        for i in range(n):
            a,b,c=meetings[i]
            p=bisect.bisect_right(end,a)-1
            dp[i]=c
            if p>=0:
                dp[i]=max(dp[i],a+c+best[p])
            el=dp[i]-b
            if i==0:
                best[i]=el
            else:
                best[i]=max(best[i-1],el)
            ans=max(ans,dp[i])
        return ans
