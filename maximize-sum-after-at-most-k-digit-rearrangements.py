class Solution:
    def maximizeSum(self, nums: list[int], k: int) -> int:
        def fn(x:int)->int:
            d=sorted(str(x),reverse=True)
            return int("".join(d))
        t=sum(nums)
        profit=[fn(x)-x for x in nums]
        profit.sort(reverse=True)
        return t+sum(profit[:k])
