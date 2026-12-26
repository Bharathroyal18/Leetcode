class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        count = 0
        current_sum = 0
        d = {0: 1}

        for i in range(len(nums)):
            current_sum = current_sum + nums[i]
            ans = current_sum - k

            if ans in d:
                count = count + d[ans]
            
            if current_sum in d:
                d[current_sum]=d[current_sum]+1
            else:
                d[current_sum]=1
        return count
