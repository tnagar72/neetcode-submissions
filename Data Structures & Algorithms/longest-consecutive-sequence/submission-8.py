class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        if not nums:
            return 0
        # put everything in set

        longest_count = 1

        hashset = set()

        for num in nums:
            hashset.add(num)
        
        for idx, num in enumerate(hashset):
            if num - 1 in hashset:
                continue
            else:
                count = 1
                curr = num
                flag = True
                while flag:
                    if curr + 1 in hashset:
                        count += 1
                        curr = curr + 1
                    else:
                        flag = False
                        break
                longest_count = max(longest_count, count)
        
        return longest_count