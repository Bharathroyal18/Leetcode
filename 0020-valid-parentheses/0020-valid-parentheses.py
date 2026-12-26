class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {"(": ")", "[": "]", "{": "}"}

        for i in range(len(s)):
            if s[i] in pairs:
                stack.append(s[i])
            else:
                if len(stack)==0:   # if not stack:
                    return False

                top = stack.pop()
                if pairs[top] != s[i]:
                    return False

                    
        return len(stack) == 0