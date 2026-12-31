class Solution:
    def trap(self, height: list[int]) -> int:
        lenth=len(height)
        maxl=[0]*lenth
        maxr=[0]*lenth
        water=0
        maxl[0] = height[0]
        for i in range(lenth):
            if i==0:
                continue
            maxl[i]=max(maxl[i-1],height[i])
        maxr[lenth-1] = height[lenth-1]
        for i in range(lenth-1,-1,-1):
            if i==lenth-1:
                continue
            maxr[i]=max(maxr[i+1],height[i])

        for i in range(lenth):
            t=min(maxr[i],maxl[i])-height[i]
            water+=max(t,0)
        return water
        