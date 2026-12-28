class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        zero_counter = 0
        prod = 1

        for num in nums:
            if num == 0:
                zero_counter += 1
            else:
                prod *= num
        
        if zero_counter >= 2:
            return [0] * len(nums)
        elif zero_counter == 1:
            result = []
            for num in nums:
                if num == 0:
                    result.append(prod)
                else:
                    result.append(0)
            return result
        else:
            result = []
            for num in nums:
                result.append(int(prod/num))
            
            return result
    
        raise NotImplementedError("")
            
        