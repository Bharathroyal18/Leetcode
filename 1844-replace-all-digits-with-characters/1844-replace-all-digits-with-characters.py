class Solution:
    def replaceDigits(self, s: str) -> str:

        ans=""

        for i in range(len(s)):
            if i%2==0:
                ans=ans+s[i]      #index 0 = [a]
            else:
                ans=ans+chr(ord(s[i-1])+int(s[i]))
        
        return ans
        

        # For s = "a1c1e1":
        #     ord("a") → 97
        #     int("1") → 1
        #     97 + 1 → 98
        #     chr(98) → "b"