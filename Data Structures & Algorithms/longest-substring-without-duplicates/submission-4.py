class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        chars = set()
        res = 0
        i = j = 0

        while j < len(s):
            if s[j] not in chars:
                chars.add(s[j])
                res = max(res, j - i + 1)
            else:
                while s[j] in chars:
                    chars.remove(s[i])
                    i += 1
                chars.add(s[j])
            j += 1
        
        return res
