class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        ans = []
        counter = 0

        for i in range(len(s)):
            if s[i] == '(':
                if counter > 0:
                    ans.append(s[i])
                counter = counter + 1

            else:
                counter = counter - 1
                if counter > 0:
                    ans.append(s[i])

        return "".join(ans)