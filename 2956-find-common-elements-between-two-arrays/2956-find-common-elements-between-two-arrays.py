class Solution:
    def findIntersectionValues(self, nums1: List[int], nums2: List[int]) -> List[int]:

        ans=[]
        
        ans1=0
        for i in range(len(nums1)):
            if nums1[i] in nums2:
                ans1=ans1+1
        
        ans2=0
        for j in range(len(nums2)):
            if nums2[j] in nums1:
                ans2=ans2+1

        ans.append(ans1)
        ans.append(ans2)

        return ans

        