class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        d={}
        for i in range(len(nums)):
            if nums[i] in d:
                d[nums[i]]=d[nums[i]]+1
            else:
                d[nums[i]]=1

        total=0
        for key in d:
            if d[key]==1:
                total=total+key
        
        return total

        