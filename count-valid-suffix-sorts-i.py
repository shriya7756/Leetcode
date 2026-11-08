class Solution:
    def countSuffix(self, nums: list[int], target: list[int]) -> int:
        if Counter(nums)!=Counter(target):
            return 0
        n=len(nums)
        a=0
        while a<n and nums[a]==target[a]:
            a=a+1
        b=n-1
        while b>0 and target[b]<=target[b-1]:
            b=b-1
        return max(0,min(a,n-1)-b+1)
