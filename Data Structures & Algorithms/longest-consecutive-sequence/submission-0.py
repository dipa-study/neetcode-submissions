class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums: return 0
        nums_set = set(nums)
        max_len = 0
        for num in nums_set:
            if num - 1 not in nums_set:
                curr = num
                curr_max = 1

                while curr + 1 in nums_set:
                    curr += 1
                    curr_max += 1
            
                max_len = max(curr_max, max_len)
        
        return max_len
