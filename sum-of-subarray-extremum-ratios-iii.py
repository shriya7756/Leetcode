class Solution:
    def extremumRatioSum(self, nums: list[int]) -> int:
        a=0
        b=0
        prev=None
        for i in nums:
            if i==prev:
                b=b+1
            else:
                b=1
                prev=i
            a=a+b
        return a
