
class Solution:
    def getRow(self, rowIndex: int) -> list[int]:

        prev_row = [1]

        for i in range(rowIndex):
            new_row = [1]

            for j in range(len(prev_row) - 1):
                new_row.append(prev_row[j] + prev_row[j + 1])

            new_row.append(1)
            prev_row = new_row

        return prev_row
