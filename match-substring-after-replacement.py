class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        mp = [set() for _ in range(128)]
        for old, new in mappings:
            mp[ord(old)].add(new)
            
        m, n = len(sub), len(s)
        
        for i in range(n - m + 1):
            ok = True
            for j in range(m):
                if s[i + j] != sub[j] and s[i + j] not in mp[ord(sub[j])]:
                    ok = False
                    break
            if ok:
                return True
        return False
