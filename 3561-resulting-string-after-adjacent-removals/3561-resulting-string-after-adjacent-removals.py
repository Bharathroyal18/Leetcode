class Solution:
    def resultingString(self, s: str) -> str:

        stack=[]

        for i in range(len(s)):
            stack.append(s[i])

            if len(stack)>=2:
                if abs(ord(stack[-1])-ord(stack[-2]))==1 or {stack[-1], stack[-2]} == {"a", "z"}:
                    stack.pop()
                    stack.pop()

        return "".join(stack)