class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:

        result=[]

        def backtrack(start,combination,total):
            if total==target:
                result.append(combination[:])
                return
            
            if total>target:
                return 
            
            for i in range(start,len(candidates)):
                combination.append(candidates[i])

                backtrack(i,combination,total+candidates[i])

                combination.pop()

        backtrack(0,[],0)

        return result
        