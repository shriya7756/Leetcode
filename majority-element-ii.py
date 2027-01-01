class Solution:
    def majorityElementTwo(self, nums):

        m=nums[0]
        m2=nums[0]
        c=0
        c2=0
        for i in nums:

            if i==m:
                c=c+1
            elif i==m2:
                c2=c2+1
            elif c==0:
                m=i
                c=1
            elif c2==0:
                m2=i
                c2=1
            else:
                c=c-1
                c2=c2-1
        v=0
        v2=0
        for i in nums:
            if i==m:
                v=v+1
            elif i==m2:
                v2=v2+1
        f=len(nums)//3
        res=[]
        if v>f:
            res.append(m)
        if m!=m2 and v2>f:
            res.append(m2)
        return res

        return m
