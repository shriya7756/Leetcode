class Solution:
    def balancedSplits(self, s: str, queries: list[str]) -> list[int]:
        n=len(s)
        f=[-1]*26
        l=[-1]*26
        for i,j in enumerate(s):
            k=ord(j)-97
            if f[k]==-1:
                f[k]=i
            l[k]=i
        present=[k for k in range(26) if f[k]!=-1]
        m={}
        def solve(x,y):
            letters=[k for k in present if x<=k<=y]
            if not letters:
                return 0
            fs=[f[k] for k in letters]
            ls=[l[k] for k in letters]
            def diff(i):
                return sum(1 for a in fs if a<=i)- sum(1 for b in ls if b>i)
            lo,hi=0,n-2
            if diff(hi)<0:
                return -1
            while lo<hi:
                mid=(lo+hi)//2
                if diff(mid)>=0:
                    hi=mid
                else:
                    lo=mid+1
            return lo if diff(lo)==0 else -1
        res=[]
        for q in queries:
            key=(ord(q[0])-97,ord(q[1])-97)
            if key not in m:
                m[key]=solve(*key)
            res.append(m[key])
        return res
