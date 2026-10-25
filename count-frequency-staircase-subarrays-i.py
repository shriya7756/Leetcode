class Solution:
    def countStaircase(self, nums: list[int]) -> int:
        n=len(nums)
        a=0
        for l in range(n):
            f={}
            p={}
            distinct=0
            sat=0
            for r in range(l,n):
                x=nums[r]
                if x not in f:
                    f[x]=0
                    distinct+=1
                    p[x]=distinct
                if f[x]==p[x]:
                    sat-=1
                f[x]+=1
                if f[x]==p[x]:
                    sat+=1
                if f[x]>p[x]:
                    break
                if sat==distinct:
                    a=a+1
        return a
