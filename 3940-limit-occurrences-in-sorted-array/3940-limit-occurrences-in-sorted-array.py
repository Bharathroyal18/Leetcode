class Solution:
    def limitOccurrences(self, nums: list[int], k: int) -> list[int]:

        ans=[]

        d={}
        for i in range(len(nums)):
            if nums[i] in d:
                d[nums[i]]=d[nums[i]]+1
            else:
                d[nums[i]]=1

        for key in d:
            if d[key]>=k:
                ans.extend([key]*k)
            else:
                ans.extend([key]*d[key])

        return ans
                