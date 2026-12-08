from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if not t:
            return ""

        required = Counter(t)
        window = Counter()

        satisfied = 0
        left = 0

        bestStart = 0
        bestLength = float("inf")

        for right, char in enumerate(s):
            window[char] += 1

            # Update satisfied requirements
            if char in required and window[char] == required[char]:
                satisfied += 1

            # Shrink while the window is valid
            while satisfied == len(required):
                length = right - left + 1

                if length < bestLength:
                    bestStart = left
                    bestLength = length

                charToRemove = s[left]
                window[charToRemove] -= 1

                if charToRemove in required and window[charToRemove] < required[charToRemove]:
                    satisfied -= 1

                left += 1

        if bestLength == float("inf"):
            return ""

        return s[bestStart:bestStart + bestLength]