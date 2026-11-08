class Solution:
    def findMismatchedSegments(self, s1: str, s2: str) -> list[list[str]]:
        n=len(s1)
        i=0
        r:list[list[str]]=[]
        while i<n:
            if s1[i]!=s2[i]:
                s=i
                while i<n and s1[i]!=s2[i]:
                    i=i+1
                r.append([s1[s:i],s2[s:i]])
            else:
                i=i+1
        return r
