class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left_array, right_array = [], []
        prod = 1
        zero_counter = 0
        result = []

        for idx in range(len(nums)):
            prod = prod * nums[idx]
            left_array.append(prod)
        
        # print("left_array:" + str(left_array))
        
        prod = 1
        for idx in range(len(nums) - 1, -1, -1):
            prod = prod * nums[idx]
            right_array.append(prod)
        right_array = right_array[::-1]

        # print("right_array:" + str(right_array))

        for idx in range(len(right_array)):
            if idx == 0:
                left_multiplier = 1
            else:
                left_multiplier = left_array[idx - 1]
            if idx == len(nums) - 1:
                right_multiplier = 1
            else:
                right_multiplier = right_array[idx + 1]

            result.append(left_multiplier *right_multiplier)
            # print(result)
        
        return result
        