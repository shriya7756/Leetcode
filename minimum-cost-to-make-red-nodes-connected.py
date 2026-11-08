class Solution:
    def minCost(self, n: int, colors: str, edges: List[List[int]]) -> int:
        a=[[] for _ in range(n)]
        for u,v in edges:
            a[u].append(v)
            a[v].append(u)
        p=[-1]*n
        o=[0]
        for u in o:
            for v in a[u]:
                if v!=p[u]:
                    p[v]=u
                    o.append(v)
        red=[0]*n
        blue=[0]*n
        s=[1]*n
        for u in reversed(o):
            for v in a[u]:
                if p[v]==u:
                    s[u]+=s[v]
            blue[u]=s[u] if colors[u]=="R" else 0
            red[u]=s[u] if colors[u]=="B" else 0
            for v in a[u]:
                if p[v]==u:
                    
                    blue[u]+=blue[v]
                    red[u]+=min(blue[v],red[v])
        t=blue[0]
        ans=t
        for u in range(n):
            ans=min(ans,t-blue[u]+red[u])
        return ans
