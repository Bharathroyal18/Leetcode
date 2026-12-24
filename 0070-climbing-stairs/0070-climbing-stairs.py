class Solution:
    def climbStairs(self, n: int) -> int:

        if n <= 1:
            return 1

        if n == 2:
            return 2

        ans = [0] * (n+1)   #dynamic programming 

        ans[1] = 1
        ans[2] = 2

        for i in range(3, n+1):
            ans[i] = ans[i-1] + ans[i-2]

        return ans[n]