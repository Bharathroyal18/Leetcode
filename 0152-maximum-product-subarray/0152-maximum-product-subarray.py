class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max_product = nums[0]
        min_product = nums[0]
        answer = nums[0]
        for i in range(1, len(nums)):
            
            current_max = max(nums[i],max_product * nums[i],min_product * nums[i])

            current_min = min(nums[i],max_product * nums[i],min_product * nums[i])

            max_product = current_max
            min_product = current_min

            answer = max(answer, max_product)
        return answer