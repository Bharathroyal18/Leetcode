class Solution:
    def toLowerCase(self, s: str) -> str:

        ans=""
        for i in range(len(s)):
            if s[i].isupper():
               ans = ans + s[i].lower()
            else:
                ans=ans+s[i]
        
        return ans

        # ans = ""

        # for i in range(len(s)):
        #     if 'A' <= s[i] <= 'Z':
        #         ans = ans + chr(ord(s[i]) + 32)
        #     else:
        #         ans = ans + s[i]

        # return ans