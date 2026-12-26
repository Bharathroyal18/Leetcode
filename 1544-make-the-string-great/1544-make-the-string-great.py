class Solution:
    def makeGood(self, s: str) -> str:

        ans=[]

        for i in range(len(s)):
            if len(ans)==0:
                ans.append(s[i])

            elif ans and ans[-1].lower() == s[i].lower() and ans[-1] != s[i]:
                ans.pop()
            
            else:
                ans.append(s[i])

        return "".join(ans)