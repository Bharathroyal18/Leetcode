class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:

        n=len(nums)      #we use left shift[<<] adds 0s to right of an binary

        total=1<<n   #1[0001]<<3 which is 0010...0100...1000 so [1000] which is 8

        ans=[]      #subsets by bit manipulation

        for i in range(total):
            val=[]
            
            for j in range(n):
                if i&(1<<j):   #if it is non zero...append[nums[j]...[ if zero ignore]
                    val.append(nums[j])
            
            ans.append(val)
        
        return ans
        