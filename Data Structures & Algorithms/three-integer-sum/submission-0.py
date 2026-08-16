import itertools
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #optimal approach 
        '''
        first sort the entire array - O(nlog(n))
        for each index i calculate for the rest of the indexes apply two sum using two pointer approach 

        '''
        nums.sort()

        res = []
        for idx, num in enumerate(nums):
            if num > 0:
                break
            if idx > 0 and num == nums[idx-1]:
                continue
            
            left, right = idx + 1, len(nums) - 1
            while left < right:
                threesum = nums[left] + nums[right] + num
                if threesum > 0:
                    right -= 1
                elif threesum < 0:
                    left += 1
                else:
                    res.append([num, nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while nums[left] == nums[left - 1] and left < right:
                        left += 1
        
        return res

                


        
        
        #bf - to get all the possible triplets and calculate the sum 
        nums.sort()
        res = []
        triplets = [list(item) for item in itertools.combinations(nums, 3)]
        for triplet in triplets:
            if sum(triplet) == 0:
                res.append(triplet)
            
        return res

        #     