class Solution:
    def countKeyChanges(self, s: str) -> int:

        ans=s.lower()

        count=0
        
        for i in range(len(ans)-1):
            if ans[i]!=ans[i+1]:
                count=count+1
        
        return count
        