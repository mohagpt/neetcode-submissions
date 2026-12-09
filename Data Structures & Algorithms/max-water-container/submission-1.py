class Solution:
    def maxArea(self, heights: List[int]) -> int:
        lo, hi = 0, len(heights) - 1
        best = 0
        while lo < hi:
            best = max(best, (hi - lo) * min(heights[lo], heights[hi]))
            if heights[lo] < heights[hi]:        # the shorter wall limits the area: move it
                lo += 1
            else:
                hi -= 1
        return best
