class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        
        d={}
        for i in range(len(s)):
            if s[i] in d:
                d[s[i]]=d[s[i]]+1
            else:
                d[s[i]]=1      #d={a:1,b:1,c:1} 

        count=0
        ans=sorted(d.values())     #d={a:1,b:1,c:1}  

        if len(d)>k:                       #k=2
            for i in range(len(d) - k):    #3-2=1  count=count+[a:1]=1
                count=count+ans[i]
            
        return count
