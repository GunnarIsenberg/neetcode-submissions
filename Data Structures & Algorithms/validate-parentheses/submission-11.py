class Solution:
    def isValid(self, s: str) -> bool:
        bracketMap = {"]" : "[", 
                        ")" : "(",
                        "}" : "{"}

        charStack = []

        for c in s:
            if c in bracketMap.keys():
                if len(charStack) < 1 or charStack[-1] != bracketMap[c]:
                    return False
                else:
                    charStack.pop(-1)
            else:
                charStack.append(c)
        
        if len(charStack) != 0:
            return False
        return True

