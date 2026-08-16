import operator
from collections import Counter
from heapq import heappush, heappop
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #brute force approach 
        # nums_count = Counter(nums)
        # nums_count = sorted(nums_count.items(), key=lambda x:x[1], reverse=True)
        # return [item[0] for item in nums_count[:k]]

        #bucket sort method 
        nums_count = Counter(nums)
        buckets = [[] for _ in range(len(nums) + 1)]

        for num , freq in nums_count.items():
            buckets[freq].append(num)
        res = []
        for bucket in reversed(buckets):
            res.extend(bucket)
            if len(res) >= k:
                return res[:k]


        # # Count the frequency of each number in nums using Counter.
        # num_frequencies = Counter(nums)
        # min_heap = []
             
        # for num, freq in num_frequencies.items():
        #     heappush(min_heap, (num, freq))
          
        #     if len(min_heap) > k:
        #         heappop(min_heap)
   
        # top_k_frequent = [pair[0] for pair in min_heap]
    
        # return top_k_frequent

