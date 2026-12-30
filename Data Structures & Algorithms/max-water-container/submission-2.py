class Solution:
    def maxArea(self, heights: List[int]) -> int:

        l, r = 0, len(heights) - 1
        max_height = 0

        while l < r:
            current_height = (r - l) * min(heights[r], heights[l])

            max_height = max(max_height, current_height)

            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1

            
        return max_height
        