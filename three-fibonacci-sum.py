class Solution:
    def threeFibonacciSum(self, n: int) -> bool:
        x,y,z=0,1,1
        while x+y+z<n:
            x,y,z=y,z,y+z
        return x+y+z==n
