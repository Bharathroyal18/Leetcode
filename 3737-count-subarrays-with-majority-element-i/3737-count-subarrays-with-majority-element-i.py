class Solution:
    def countMajoritySubarrays(self, nums: List[int], target: int) -> int:

        count = 0

        for i in range(len(nums)):

            freq = 0

            for j in range(i, len(nums)):

                if nums[j] == target:
                    freq = freq + 1

                length = j - i + 1

                if freq > length // 2:
                    count = count + 1

        return count


        # count=0
        # for i in range(len(nums)):
        #     for j in range(i,len(nums)):     #o(n2)

        #         ans=nums[i:j+1]              #0(n3)

        #         ans.sort()                   #total O(n3logn)too slow
                
        #         val=len(ans)
                
        #         if ans.count(target) > val // 2:
        #             count=count+1

            
        # return count
        