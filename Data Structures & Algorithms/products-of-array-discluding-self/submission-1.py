class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod = [1] * len(nums)

        for i in range(len(nums)):
            tmp = 1
            for j in range(len(nums)):
                if j != i:
                    tmp *= nums[j]
            prod[i] = tmp
        
        return prod


