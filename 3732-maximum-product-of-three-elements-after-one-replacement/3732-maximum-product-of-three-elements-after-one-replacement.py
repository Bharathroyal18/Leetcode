class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        nums.sort()

        val1 = nums[-1] * nums[-2]    #highest positive
        val2 = nums[0] * nums[1]      #highest positive

        val3 = nums[0] * nums[-1]     #highest negative

        ans = max(val1, val2)
        min_val = min(val1, val2, val3)

        result1 = ans * 100000
        result2 = min_val * -100000

        return max(result1, result2)