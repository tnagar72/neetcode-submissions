class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashsett = set()

        for num in nums:
            if num in hashsett:
                return True
            else:
                hashsett.add(num)
            
        return False
        