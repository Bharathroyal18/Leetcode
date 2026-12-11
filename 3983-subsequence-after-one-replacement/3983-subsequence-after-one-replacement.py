class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:

        i=0
        j=0
        n=len(s)

        for k in range(len(t)):
            if t[k]==s[i]:
                i=i+1

            i=max(i,j+1)

            if t[k]==s[j]:
                j=j+1
            
            if i==n:
                return True
        
        return False