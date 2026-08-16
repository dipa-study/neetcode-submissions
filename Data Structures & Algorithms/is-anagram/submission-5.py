class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #sample check 
        if len(s) != len(t): return False

        #hashmap approach 
        hms , hmt = {} , {}

        for i in range(len(s)):
            hms[s[i]] = 1 + hms.get(s[i],0)
            hmt[t[i]] = 1 + hmt.get(t[i],0)
        return hms == hmt

