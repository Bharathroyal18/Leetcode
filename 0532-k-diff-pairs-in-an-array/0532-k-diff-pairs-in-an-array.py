class Solution:
    def findPairs(self, nums: List[int], k: int) -> int:

        d={}
        for i in range(len(nums)):
            if nums[i] in d:
                d[nums[i]]=d[nums[i]]+1
            else:
                d[nums[i]]=1

        count=0

        if k==0:
            for key in d:
                if d[key]>1:
                    count=count+1
        if k>0:
            for key in d:
                if key + k in d:
                    count = count + 1
        
        return count

        # if k < 0:
        #     return 0

        # if k == 0:
        #     return int(len(nums) != len(set(nums)))

        # nums = list(set(nums))
        # count = 0

        # for i in range(len(nums)):
        #     for j in range(i + 1, len(nums)):
        #         if abs(nums[i] - nums[j]) == k and i!=j:
        #             count += 1

        # return count