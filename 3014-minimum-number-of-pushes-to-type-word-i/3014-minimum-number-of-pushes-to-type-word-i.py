class Solution:
    def minimumPushes(self, word: str) -> int:

        s = len(word)
        count = 0

        if s <= 8:
            count = s

        elif s <= 16:
            count = 8 + (s - 8) * 2

        elif s <= 24:
            count = 8 + 8 * 2 + (s - 16) * 3
            
        else:
            count = 8 + 8 * 2 + 8 * 3 + (s - 24) * 4

        return count