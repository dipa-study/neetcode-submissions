class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
         
        res = [1] * len(nums)
        for i in range(len(nums)):
            idx_prd = 1
            for j in range(len(nums)):
                if i != j:
                    idx_prd *= nums[j]
            
            res[i] = idx_prd
        
        return res


