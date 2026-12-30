class Solution:
    def trap(self, height: List[int]) -> int:

        pref_left = []
        maximum = 0

        for idx, currheight in enumerate(height):
            maximum = max(maximum, height[idx])
            pref_left.append(maximum)


        maximum = 0
        pref_right = []

        for idx in range(len(height) - 1, -1, -1):

            maximum = max(maximum, height[idx])
            pref_right.append(maximum)
        pref_right.reverse()

        sum = 0

        for idx, currheight in enumerate(height):
            
            if min(pref_left[idx], pref_right[idx]) - currheight >= 0:
                sum += min(pref_left[idx], pref_right[idx]) - currheight

        return sum
            
        