class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # return len(nums) != len(set(nums))
        # sorting approach 
        # nums = sorted(nums)
        # for idx in range(len(nums) - 1):
        #     if nums[idx] == nums[idx + 1]:
        #         return True
        
        # return False

        # Hashset approach 
        nums_present = []
        for num in nums:
            if num in nums_present:
                return True 
            else:
                nums_present.append(num)
        return False

    
    
    
        # nums_set = []
        # for num in nums:
        #     if num in nums_set:
        #         return True
        #     else:
        #         nums_set.append(num)
        # return False            