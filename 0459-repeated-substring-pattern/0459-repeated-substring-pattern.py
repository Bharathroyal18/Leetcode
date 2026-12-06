class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        

        for i in range(1,len(s)//2+1):
            pattern=s[:i]

            if pattern*(len(s)//len(pattern))==s:
                return True
        

        return False