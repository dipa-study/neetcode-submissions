class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #Hashmap approach 
        hm = {}
        for idx, elem in enumerate(nums):
            if target - elem in hm:
                return[hm[target - elem], idx]
            else:
                hm[elem] = idx
        #brute force
        # for i in range(len(nums) - 1):
        #     for j in range(i + 1 , len(nums)):
        #         if nums[i] + nums[j] == target:
        #             return [i,j]
    








































        # # nums.sort()  # Sort the array in-place
        # left, right = 0, len(nums) - 1

        # while left < right:
        #     current_sum = nums[left] + nums[right]

        #     if current_sum == target:
        #         return [left, right]
        #     elif current_sum < target:
        #         left += 1
        #     else:
        #         right -= 1

        # return []  # No solution found
        
        # nums.sort()

        # left, right = 0, len(nums) - 1
        # while left < right:
        #     pts_sum = nums[left] + nums[right]
        #     if pts_sum == target: return [left, right]
        #     elif pts_sum > target: right -= 1
        #     else: left += 1
        # return []      
        prev_map = {}
        for idx, num in enumerate(nums):
            if target - num in prev_map.keys():
                return [prev_map[target - num], idx]
            else:
                prev_map[num] = idx 

