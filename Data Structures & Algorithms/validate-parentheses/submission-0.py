class Solution:
    def isValid(self, s: str) -> bool:
        matchOpenCh = {
            "}": "{",
            "]": "[",
            ")": "(",
        }
        stack = []
        for i in range(len(s)):
            if s[i] not in matchOpenCh:
                stack.append(s[i])
            else:
                if len(stack) < 1 or stack[len(stack)-1] != matchOpenCh[s[i]]:
                    return False
                else:
                    stack.pop()
        return len(stack) == 0   
