class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        b={}
        for i in arr:
                b[i]=b.get(i,0)+1
        c=[]
        for i in b:

            if b[i]==1:
                c.append(i)
            else:
                continue
        return c[k-1] if len(c) >= k else ""
            