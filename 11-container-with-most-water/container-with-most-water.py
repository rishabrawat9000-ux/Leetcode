class Solution:
    def maxArea(self, height: list[int]) -> int:
        water=0
        i,j=0,len(height)-1
        while(i<j):
            total=(j-i)*min(height[i],height[j])
            water=max(total,water)
            if height[i]<height[j]:
                i+=1
            else:
                j-=1
            
        return water

        