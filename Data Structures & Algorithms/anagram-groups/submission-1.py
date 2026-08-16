class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list) # to map char cont : list of all matching anagrams

        for s in strs:
            count = [0] * 26

            for c in s:
                count[ord(c)-ord("a")] += 1
            
            res[tuple(count)].append(s) # in python list cannot be keys so we convert it into an inmutable tuple 
        return res.values()
        #time complexity - O(n*m) -> n length of array and m - length of each string 
        #space complexity - O(n)

        