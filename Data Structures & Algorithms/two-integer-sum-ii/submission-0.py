class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        hashmap = dict()

        for idx, num in enumerate(numbers):
            if target - num in hashmap:
                return [hashmap[target-num]+1, idx+1]
            else:
                hashmap[num] = idx
        
        raise NotImplementedError()
        