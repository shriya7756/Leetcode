class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        s=list(hamsters)
        a=0
        n=len(s)
        for i,c in enumerate(s):
            if c!='H':
                continue
            if i and s[i-1]=='B':
                continue
            if i+1<n and s[i+1]=='.':
                s[i+1]='B'
                a+=1
            elif i and s[i-1]=='.':
                s[i-1]='B'
                a+=1
            else:
                return -1
        return a
