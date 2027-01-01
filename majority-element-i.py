class Solution:
    def majorityElement(self, nums):
        m=None
        c=0
        for i in nums:
            if c==0:
                m=i
            if m==i:
                c=c+1
            else:
                c=c-1
        return m
