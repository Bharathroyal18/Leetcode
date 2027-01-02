class Solution:
    def secondHighest(self, s: str) -> int:
    
        ans=[]
        for i in range(len(s)):
            if s[i].isdigit():
                ans.append(int(s[i]))

        # ans.sort()
        # val=set(ans)

        val = sorted(set(ans))

        if len(val)>=2:
            return val[-2]
        else:
            return -1