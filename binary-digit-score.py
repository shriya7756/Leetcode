class Solution:
    def calculateScore(self, a: int, b: int) -> int:
        a1=a.bit_count()
        a2=b.bit_count()
        if a1>=a2:
            return a1*a2
        return a2//a1
