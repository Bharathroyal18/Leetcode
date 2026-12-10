class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:

        ans = nums.copy()
        d = {}

        for i in range(len(ans)):
            d[ans[i]] = i

        for i in range(len(operations)):
            old = operations[i][0]
            new = operations[i][1]

            index = d[old]
            ans[index] = new

            del d[old]
            d[new] = index

        return ans

        # ans = nums.copy()
        # for i in range(len(operations)):
        #     if operations[i][0] in ans:
        #         index = ans.index(operations[i][0])
        #         ans[index] = operations[i][1]

        # return ans