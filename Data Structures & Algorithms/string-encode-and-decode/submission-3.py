class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""

        for string in strs:
            res = res + str(len(string)) + "#" + string
        
        return res

    def decode(self, s: str) -> List[str]:

        res = []
        i = 0
        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1
            length = int(s[i:j])
            word = s[j+1:j+1+length]
            res.append(word)
            i = 1 + j + length
        
        return res
