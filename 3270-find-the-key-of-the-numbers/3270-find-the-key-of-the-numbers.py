class Solution:
    def generateKey(self, num1: int, num2: int, num3: int) -> int:


        num1 = str(num1).zfill(4)   #num1=987-->0987
        num2 = str(num2).zfill(4)   #num2=879-->0879
        num3 = str(num3).zfill(4)   #num3=798-->0798

        ans=""
        ans=ans+str(min(num1[0], num2[0], num3[0]))
        ans=ans+str(min(num1[1], num2[1], num3[1]))
        ans=ans+str(min(num1[2], num2[2], num3[2]))
        ans=ans+str(min(num1[3], num2[3], num3[3]))
        
        return int(ans)