class Solution:
    def isMiddleElementUnique(self, nums: list[int]) -> bool:

        
        d={}
        for i in range(len(nums)):
            if nums[i] in d:
                d[nums[i]]=d[nums[i]]+1
            else:
                d[nums[i]]=1

        mid=len(nums)//2

        for key in d:
            if d[nums[mid]]==1:
                return True
            else:
                return False
        