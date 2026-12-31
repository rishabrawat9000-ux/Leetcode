class Solution:
    def trap(self, height: list[int]) -> int:
        if not height: return 0
        water=0
        i,j=0,len(height)-1
        maxl=height[i]
        maxr=height[j]
        while(i<j):
            if maxl<maxr:
                i+=1
                maxl=max(maxl,height[i])
                water+=maxl-height[i]
                
            else:
                j-=1
                maxr=max(maxr,height[j])
                water+=maxr-height[j]
               
        return water

        