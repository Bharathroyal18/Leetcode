class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:

        d={}
        for i in range(len(bulbs)):
            if bulbs[i] in d:
                d[bulbs[i]]=d[bulbs[i]]+1
            else:
                d[bulbs[i]]=1

        ans=[]
        for key in d:
            if d[key]%2!=0:
                ans.append(key)
        
        ans.sort()
        
        return ans


        