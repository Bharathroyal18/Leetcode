class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        
        d={}
        for i in range(len(s)):
            if s[i] in d:
                d[s[i]]=d[s[i]]+1
            else:
                d[s[i]]=1

        count=0
        ans=sorted(d.values())

        if len(d)>k:
            for i in range(len(d) - k):
                count=count+ans[i]
            
        return count
