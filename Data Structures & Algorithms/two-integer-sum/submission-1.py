class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        index_storer = dict()

        for idx, num in enumerate(nums):
            if (target - num) in index_storer:
                return [index_storer[target - num], idx]
            else:
                index_storer[num] = idx
        
                
                

        