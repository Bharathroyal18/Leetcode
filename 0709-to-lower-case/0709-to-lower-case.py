class Solution:
    def toLowerCase(self, s: str) -> str:

        ans=""
        for i in range(len(s)):
            if s[i].isupper():
               ans = ans + s[i].lower()
            else:
                ans=ans+s[i]
        
        return ans