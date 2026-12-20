class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:

        total = 0

        for i in range(len(nums)):

            mx = nums[i]
            mn = nums[i]

            for j in range(i, len(nums)):

                mx = max(mx, nums[j])
                mn = min(mn, nums[j])

                total = total + mx - mn

        return total

        # total=0

        # for i in range(len(nums)):
        #     for j in range(i,len(nums)):

        #         mx=max(nums[i:j+1])
        #         mn=min(nums[i:j+1])
                
        #         ans=mx-mn
        #         total=total+ans

        # return total
        

        
        