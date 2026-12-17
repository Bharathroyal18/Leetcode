class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:

        ans = set(allowed)   #allowed = "ab"  ans={a,b}
        count = 0
        
        for i in words:                   # words = ["ad","bd","aaab"]
            for letter in i:           #i= ["a","d"]    ["b","d"]   ["a","a","a","b"]
                if letter not in ans:        
                    count = count + 1          #count=3
                    break     #As soon as one character is not present in ans[break]
        
        return len(words) - count         #5-3[count]= 2