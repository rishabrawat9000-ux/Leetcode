class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        set1=set(nums)
        n=len(nums)//2
        longest=0
        for i in nums:
            if (i-1) not in set1:
                length=0
                while(i+length) in set1:
                    length+=1
                longest = max(length,longest)
                if longest>n:
                    return longest
        return longest
                        
        