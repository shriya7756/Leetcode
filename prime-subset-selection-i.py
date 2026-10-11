class Solution:
    def maxPrimes(self, n: int, s: int) -> list[int]:
        if n<2 or s<2:
            return []
        x=bytearray(b'\x01')*(n+1)
        x[0]=x[1]=0
        for i in range(2,int(n**0.5)+1):
            if x[i]:
                x[i*i:n+1:i]=b'\x00'*(((n-i*i)//i)+1)
        res=[]
        for i in range(2,n+1):
            if x[i]:
                if s<i:
                    break
                res.append(i)
                s=s-i
        return res
