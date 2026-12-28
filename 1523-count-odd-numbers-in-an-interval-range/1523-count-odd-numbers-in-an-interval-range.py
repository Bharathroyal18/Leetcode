class Solution:
    def countOdds(self, low: int, high: int) -> int:

        # count=0
        # for i in range(low,high+1):
        #     if i%2!=0:
        #         count=count+1
        
        # return count
        
        low=low//2
        high=(high+1)//2

        return high-low