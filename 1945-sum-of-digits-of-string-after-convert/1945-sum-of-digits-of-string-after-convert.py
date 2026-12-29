class Solution:
    def getLucky(self, s: str, k: int) -> int:

        ans=""
        for i in range(len(s)):
            ans=ans+str(ord(s[i])-96)  #ord("z") is 122...so 122-96=26

        val=int(ans)

        for i in range(k):
            total=0

            while val!=0:
                z=val%10
                total=total+z

                val=val//10

            val=total

        return total        