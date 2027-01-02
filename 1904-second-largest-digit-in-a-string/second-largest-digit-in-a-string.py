class Solution:
    def secondHighest(self, s: str) -> int:
        arr=SortedSet()
        for i in s:
            if i.isalpha():
                continue
            else:
                arr.add(int(i))
        
        return arr[-2] if len(arr)>=2 else -1

            
        