class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        ans = set(nums)
        longest = 0
        for i in ans:
            if i - 1 not in ans:
                count = 1                            #o(n)
                while i + count in ans:
                    count = count + 1
                longest = max(longest, count)
        return longest

        # nums.sort()
        # count = 1
        # longest = 1                                   #O(nlogn)
        # for i in range(len(nums) - 1):
        #     if nums[i + 1] == nums[i]:
        #         continue
        #     elif nums[i + 1] == nums[i] + 1:
        #         count += 1
        #     else:
        #         count = 1
        #     longest = max(longest, count)
        # return (longest)
                