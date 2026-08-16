class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prev_map = {}
        for idx, num in enumerate(nums):
            if target - num in prev_map.keys():
                return [prev_map[target - num], idx]
            else:
                prev_map[num] = idx 
                   
