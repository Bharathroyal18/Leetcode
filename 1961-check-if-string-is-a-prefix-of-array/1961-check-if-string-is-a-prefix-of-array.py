class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:

        ans=""
        for i in range(len(words)):
            ans=ans+words[i]

            if ans==s:       #iloveleetcode==iloveleetcode
                return True
            
            if len(ans)>len(s):   #iloveleetcodeapples(19)>iloveleetcode(13)
                return False
        
        return False
        
        # ans = ""
        # for k in range(len(words)):
        #     ans = ans + words[k]

        # i = 0
        # j = 0

        # while  len(s)>i and len(ans)>j:
        #     if s[i] == ans[j]:
        #         i += 1
        #         j += 1
        #     else:
        #         break
            
        #     if i==len(s):
        #         return True
        
        # return False