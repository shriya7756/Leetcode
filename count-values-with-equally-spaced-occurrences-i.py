class Solution:
    def countSpecialIntegers(self, nums: list[int]) -> int:
        a=defaultdict(list)
        for i,num in enumerate(nums):
            a[num].append(i)
        c=0
        for j in a.values():
            if len(j)==3:
                if j[1]-j[0]==j[2]-j[1]:
                    c=c+1
        return c
