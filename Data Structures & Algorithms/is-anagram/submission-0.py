class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        counts1 = {}
        counts2 = {}
        for c in s:
            counts1[c] = counts1.get(c, 0) + 1
        for c in t:
            counts2[c] = counts2.get(c, 0) + 1
        
        if counts1 == counts2:
            return True
        return False
        