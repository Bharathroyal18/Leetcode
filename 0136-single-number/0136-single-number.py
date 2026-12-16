class Solution:
    def singleNumber(self, nums: list[int]) -> int:

        ans=0
        for i in range(len(nums)):
            ans=ans^nums[i]
        
        return ans
        
        # d={}
        # for i in range(len(nums)):
        #     if nums[i] in d:
        #         d[nums[i]]=d[nums[i]]+1
        #     else:
        #         d[nums[i]]=1              hashing and freq count
        # for key in d:
        #     if d[key]==1:
        #         return(key)
        