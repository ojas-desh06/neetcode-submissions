class Solution:

    def encode(self, strs: List[str]) -> str:
        result = []
        for s in strs:
             result.append(str(len(s)) + "#" + s)
        return "".join(result)

    def decode(self, s: str) -> List[str]:
        i = 0
        result = []
        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            strLength = int(s[i:j])
            result.append(s[j+1:(j+1) + (strLength)])
            i = (j+1) + (strLength)    
        return result
            

            
