class Solution:
    def trap(self, height: List[int]) -> int:
        
        # initialize pointers
        lp, rp = 0, len(height) - 1

        # intialize max left and right heights
        lmax, rmax = height[lp], height[rp]

        res = 0

        # empty edge case
        if not height:
            return 0

        # converge pointers
        while lp < rp:
            if lmax < rmax:
                lp += 1
                lmax = max(lmax, height[lp])
                res += lmax - height[lp]
            else:
                rp -= 1
                rmax = max(rmax, height[rp])
                res += rmax - height[rp]
        
        return res