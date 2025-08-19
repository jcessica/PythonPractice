from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        indexed_nums = [(num,i) for (i,num) in enumerate(nums)]
        indexed_nums.sort(key = lambda x: x[0])


        
        def binary_search(indexed_nums,lo,hi,diff):

            while lo <= hi:
                mid = lo + (hi - lo) // 2
                if indexed_nums[mid][0] == diff:
                    return indexed_nums[mid][1]
                elif diff < indexed_nums[mid][0]:
                    hi = mid - 1
                else:
                    lo = mid + 1
            return None


        result = None       
        indx = 0

        for indx, (num,i) in enumerate(indexed_nums):
            diff = target - num
            if diff < num:
                lo = 0
                hi = indx - 1
            else:
                lo = indx + 1
                hi = len(indexed_nums) - 1
            result = binary_search(indexed_nums,lo,hi,diff)
            if result is not None:
                return [indexed_nums[indx][1],result]