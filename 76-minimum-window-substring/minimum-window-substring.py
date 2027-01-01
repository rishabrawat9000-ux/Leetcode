class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if  t=="":
            return ""


        count=Counter(t)
        window={}

        have=0
        need=len(count)
        
        res=[-1,-1]
        reslen=float("inf")

        i=0
        for j in range(len(s)):
            c=s[j]
            window[c]=window.get(c,0)+1

            if c in count and window[c]==count[c]:
                have+=1

            while need==have:
                if (j-i+1)<reslen:
                    res=[i,j]
                    reslen=j-i+1
                window[s[i]]-=1
                if s[i] in count and window[s[i]]<count[s[i]]:
                    have-=1
                i+=1
        l,r=res
        return s[l:r+1] if reslen != float("inf") else ""