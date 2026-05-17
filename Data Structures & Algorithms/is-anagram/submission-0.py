class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        tally = {}
        if len(s) != len(t):
            return False 
        for item in s:
            tally[item] = tally.get(item, 0) + 1
        for item in t:
            if item  not in tally or tally[item] == 0:
                return False
            tally[item] -= 1      
        return True    
