class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums: return 0
        if len(nums) == 1: return 1

        #Brute force solution to consider every element as start - O(N^2)
        #sub optimal - sort and check for low and sequence length - O(NlogN)
        longest_seq, current_seq = 1, 1
        uni_nums = sorted(list(set(nums)))
        
        for i in range(1, len(uni_nums)):
            if uni_nums[i] == uni_nums[i - 1] + 1:
                current_seq += 1
            else:
                current_seq = 1
        
            longest_seq = max(current_seq , longest_seq)
            

        return longest_seq
