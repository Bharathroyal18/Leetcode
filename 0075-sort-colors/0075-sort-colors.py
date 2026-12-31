class Solution:
    def sortColors(self, nums: list[int]) -> None:

        low = 0
        mid = 0
        high = len(nums) - 1

        while mid <= high:

            if nums[mid] == 0:
                nums[low], nums[mid] = nums[mid], nums[low]
                low = low + 1
                mid = mid + 1

            elif nums[mid] == 1:
                mid = mid + 1

            elif nums[mid] == 2:
                nums[mid], nums[high] = nums[high], nums[mid]
                high = high - 1

        # n=len(nums)
        # for i in range(n):
        #     swapped=False
        #     for j in range(n-i-1):
        #         if nums[j]>nums[j+1]:
        #             nums[j],nums[j+1]=nums[j+1],nums[j]
        #             swapped=True
        #     if swapped==False:
        #         break
        # return nums

        