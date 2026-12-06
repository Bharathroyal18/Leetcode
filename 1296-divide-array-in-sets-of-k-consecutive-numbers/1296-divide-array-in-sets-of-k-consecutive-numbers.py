class Solution:
    def isPossibleDivide(self, nums: list[int], k: int) -> bool:

        if len(nums) % k != 0:
            return False

        d = {}

        for i in range(len(nums)):
            if nums[i] in d:
                d[nums[i]] = d[nums[i]] + 1
            else:
                d[nums[i]] = 1

        for num in sorted(d):
            if d[num] > 0:
                count = d[num]

                for i in range(k):
                    if d.get(num + i, 0) < count:
                        return False

                    d[num + i] =  d[num + i] - count

        return True