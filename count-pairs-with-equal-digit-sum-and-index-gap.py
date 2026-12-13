class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        from collections import Counter
        c=Counter()
        res=0
        for i,j in enumerate(nums):
            k=i-max(1,d)
            if k>=0:
                c[sum(map(int,str(nums[k])))]+=1
            res=res+c[sum(map(int,str(j)))]
        return res
