class Solution:
    def applyOperations(self, nums: list[int]) -> list[int]:
        
        for right in range(len(nums)-1):
            if nums[right]==nums[right+1]:
                nums[right]=nums[right]*2
                nums[right+1]=0
                
        left=0
        for right in range(len(nums)):
            if nums[right]!=0:
                nums[left],nums[right]=nums[right],nums[left]
                left=left+1
            
        return nums
        