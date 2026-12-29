class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        nums.sort()

        returnn = set()
        duplicate = set()

        for idx, num in enumerate(nums):
            if num in duplicate:
                continue
            else:
                duplicate.add(num)
            target = - num

            l = 0
            r = len(nums) - 1

            while l < r:
                if l == idx:
                    l+=1
                    continue
                if r == idx:
                    r -= 1
                    continue
                if nums[l] + nums[r] < target:
                    l+=1
                elif nums[l] + nums[r] > target:
                    r -=1
                else:
                    returnn.add(tuple(sorted([num, nums[l], nums[r]])))
                    l+=1                                                
                    r-=1
                    continue
        return [list(item) for item in returnn]
            
        


        