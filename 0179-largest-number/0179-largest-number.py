class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        
        ans=[]
        for i in range(len(nums)):
            ans.append(str(nums[i]))

        nums=ans

        n=len(nums)
        for i in range(n):
            swapped = False

            for j in range(n-i-1):

                if nums[j] + nums[j+1] < nums[j+1] + nums[j]:
                    nums[j], nums[j+1] = nums[j+1], nums[j]
                    swapped = True

            if not swapped:
                break

        if nums[0] == "0":
            return "0"

        return "".join(nums)