class Solution:
    def smallestIndex(self, nums: List[int]) -> int:

        for i in range(len(nums)):

            ans = str(nums[i])

            value_sum = 0

            for digit in ans:
                value_sum = value_sum + int(digit)

            if value_sum == i:
                return i

        return -1
                