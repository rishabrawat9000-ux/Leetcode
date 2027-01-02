class Solution:
    def secondHighest(self, s: str) -> int:
        arr=set()
        for i in s:
            if i.isdigit():
                arr.add(int(i))
        arr=sorted(arr)
        return arr[-2] if len(arr)>=2 else -1

            
        