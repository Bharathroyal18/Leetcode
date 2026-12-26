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

# If s[i] == '(' and counter == 0, skip s[i].
# If s[i] == ')' and after decrementing counter == 0, skip s[i].
# Otherwise, append s[i] to ans.


#NOTE== We skip only the outermost opening bracket when counter is 0 before incrementing. Not whenever counter is 1.