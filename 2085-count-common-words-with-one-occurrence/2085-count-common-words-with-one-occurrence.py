class Solution:
    def countWords(self, words1: list[str], words2: list[str]) -> int:

        count=0
        for i in range(len(words1)):
            
            if words1[i] in words2 and words1[i] not in words1[:i]+words1[i+1:] and words2.count(words1[i]) == 1:

                count=count+1
            
        return count
        