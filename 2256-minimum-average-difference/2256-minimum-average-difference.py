class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:

        left_sum=0
        right_sum=sum(nums)
        n=len(nums)

        min_value=float("inf")
        min_index=0

        for i in range(len(nums)):
            left_sum=left_sum+nums[i]
            right_sum=right_sum-nums[i]

            left_avg=left_sum//(i+1)

            if i==n-1:
                right_avg=0
            else:
                right_avg=right_sum//(n-i-1)

            diff=abs(left_avg-right_avg)

            if diff<min_value:
                min_value=diff
                min_index=i
        
        return min_index
        