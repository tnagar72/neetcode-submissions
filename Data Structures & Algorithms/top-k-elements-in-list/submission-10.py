class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}

        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        freq = sorted(freq.keys(), key = lambda key: freq[key], reverse = True)
        return freq[:k]