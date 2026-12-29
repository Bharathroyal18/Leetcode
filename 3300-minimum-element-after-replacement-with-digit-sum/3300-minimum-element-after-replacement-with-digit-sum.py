class Solution:
    def minElement(self, nums: List[int]) -> int:

        k=[]

        for i in range(len(nums)):
            total=0
            val=nums[i]

            while val!=0:
                ans=val%10
                total=total+ans

                val=val//10

            k.append(total)
        
        return min(k)
        