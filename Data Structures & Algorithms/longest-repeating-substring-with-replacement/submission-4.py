class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        charMap = {}

        i = j = 0

        while i < len(s):
            charMap[s[i]] = charMap.get(s[i], 0) + 1

            while (i - j + 1) - max(charMap.values()) > k:
                charMap[s[j]] -= 1
                j += 1
            
            res = max(res, i - j + 1)
            i += 1
        
        return res
