class Solution:
    def repeatedCharacter(self, s: str) -> str:

        # d={}
        # for i in range(len(s)):
        #     if s[i] in d:
        #         d[s[i]]=d[s[i]]+1
        #     else:
        #         d[s[i]]=1
            
        # for key in d:
        #     if d[key]==2:
        #         return key
        #         break

        d = {}

        for i in range(len(s)):
            if s[i] in d:
                return s[i]
            else:
                d[s[i]] = 1

        return ""
        