class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # width (lp - rp)
        # height ( min(lp, rp)
        # area = width * height

        lp, rp = 0, len(heights) - 1
        res = 0
        while lp < rp:
            area = (rp - lp) * min(heights[lp], heights[rp])
            if res < area:
                res = area
            if heights[lp] < heights[rp]:
                lp += 1
            else:
                rp -= 1
        
        return res
