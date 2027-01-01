class Solution:
    def trap(self, height: List[int]) -> int:
        water = 0

        if not height: return 0

        l, r = 0, len(height)-1
        maxl, maxr = height[0], height[(len(height))-1]
        while l < r:
            if maxl < maxr:
                l+=1
                maxl = max(maxl, height[l])
                if maxl-height[l] >= 0:
                    water+=maxl-height[l]
            elif maxl >= maxr:
                r-=1
                maxr = max(maxr, height[r])
                if maxr-height[r] >= 0:
                    water+=maxr-height[r]
        return water