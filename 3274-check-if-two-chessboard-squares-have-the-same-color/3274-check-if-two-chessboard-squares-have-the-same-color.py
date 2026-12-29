class Solution:
    def checkTwoChessboards(self, coordinate1: str, coordinate2: str) -> bool:


        c1 = ord(coordinate1[0]) + int(coordinate1[1])
        c2 = ord(coordinate2[0]) + int(coordinate2[1])

        if c1%2==c2%2:
            return True
        else:
            return False        
    
    # c1 % 2  c2 % 2   Result
        # 0	    0	    True
        # 1	    1	    True
        # 0	    1	    False
        # 1	    0	    False