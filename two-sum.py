class Solution:
    def twoSum(self,nums,target):
        seen={}
        for i,num in enumerate(nums):
            com=target-num
            if com in seen:
                return [i,seen[com]]
            seen[num]=i
        return []
