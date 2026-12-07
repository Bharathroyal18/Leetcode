
class Solution:
    def minimumBuckets(self, hamsters: str) -> int:

        hamsters = list(hamsters)
        count = 0

        for i in range(len(hamsters)):

            if hamsters[i] == "H":

                # # Already fed by left bucket
                if i > 0 and hamsters[i-1] == "B":
                    continue

                # # Already fed by right bucket
                if i + 1 < len(hamsters) and hamsters[i+1] == "B":
                    continue

                # Place bucket on right
                if i + 1 < len(hamsters) and hamsters[i+1] == ".":
                    hamsters[i+1] = "B"
                    count += 1

                # Otherwise place bucket on left
                elif i - 1 >= 0 and hamsters[i-1] == ".":
                    hamsters[i-1] = "B"
                    count += 1

                else:
                    return -1

        return count
