class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pref_prod  = [1] * len(nums)
        
        for i in range(1,len(nums)):
            pref_prod[i] = nums[i-1] * pref_prod[i-1]

        suff_prod = 1
        for i in range(len(nums)-1, -1, -1):
            pref_prod[i] *= suff_prod
            suff_prod *= nums[i]
        
        return pref_prod


        # rev_nums = nums[::-1]
        # prod = [1] * len(nums)

        # for i in range(len(nums)):
        #     tmp = 1
        #     for j in range(len(nums)):
        #         if j != i:
        #             tmp *= nums[j]
        #     prod[i] = tmp
        
        return prod


