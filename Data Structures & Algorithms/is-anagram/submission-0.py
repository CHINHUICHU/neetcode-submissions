class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        d = defaultdict(int)
        for c in s:
            d[c] += 1
        
        for c in t:
            if c not in d or d[c] == 0:
                return False
            d[c] -= 1
                
        for v in d.values():
            if v != 0:
                return False
        
        return True

        