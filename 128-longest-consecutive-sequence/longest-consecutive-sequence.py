class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        set1=set(nums)
        longest=0

        for i in set1:
            if (i-1) not in set1:
                length=0
                while(i+length) in set1:
                    length+=1
                longest = max(length,longest)

        return longest
                        
        