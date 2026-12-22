class Solution:
    def minimumPushes(self, word: str) -> int:

        s = len(word)
        count = 0

        if s <= 8:
            count = s

        elif s <= 16:
            count = 8 + 2*(s - 8)

        elif s <= 24:
            count = 8 + 2*8  + 3*(s - 16)
            
        else:
            count = 8 + 2*8 + 3*8 + 4*(s - 24)

        return count

  #Letters	       Pushes per letter    	Total pushes
  
    # a–h	            1	                    1 × 8
    # i–p	            2	                    2 × 8
    # q–x	            3	                    3 × 8
    # y–z	            4	                    4 × 2