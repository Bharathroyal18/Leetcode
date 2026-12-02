class Solution:
    def generate(self, numRows: int) -> list[list[int]]:

        prev_row = [1]
        result = [[1]]

        for i in range(numRows - 1):
            new_row = [1]

            for j in range(len(prev_row) - 1):
                new_row.append(prev_row[j] + prev_row[j+1])

            new_row.append(1)

            result.append(new_row)
            prev_row = new_row

        return result