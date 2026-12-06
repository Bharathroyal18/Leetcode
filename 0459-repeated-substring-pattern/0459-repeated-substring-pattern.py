class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        

        for i in range(1,len(s)//2+1):
            pattern=s[:i]

            if pattern*(len(s)//len(pattern))==s:
                return True
        

        return False


#example 3
#s=abc abc abc abc    len(s)=12 

# 12//2+1=7   range(1,7)  pattern=s[:i]   pattern=abcabc  

#         pattern*(12//6=2)= abcabc*2=abcabc abcabc
#             return True