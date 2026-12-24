class Solution:
    def bulbSwitch(self, n: int) -> int:

        # return int(sqrt(n))
        
        return int(n ** 0.5)
         
         #if n=5 the bulb on at(1,4) sqrt of 5 is 2.236 (int(2.236))--> 2

        # round1 [on on on on on]
        # round2 [on off on off on]
        # round3 [on off off off on]
        # round4 [on off off on on]
        # round5 [#on off off #on off]

        # so only in square position is bulb is on 

        