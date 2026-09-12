class Solution:
    def countSpecialIntegers(self, nums: list[int]) -> int:
        a=nums
        from collections import defaultdict
        d=defaultdict(list)
        for i,num in enumerate(a):
            d[num].append(i)
        c=0
        for j in d.values():
            if len(j)>=3:
                diff=j[1]-j[0]
                e=True
                for k in range(2,len(j)):
                    if j[k]-j[k-1]!=diff:
                        e=False
                        break
                if e:
                    c=c+1
        return c
