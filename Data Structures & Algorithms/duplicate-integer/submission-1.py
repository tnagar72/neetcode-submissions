class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        num_hash = dict()

        for num in nums:
            if num in num_hash:
                return True
            else:
                num_hash[num] = 0
            
        return False
        