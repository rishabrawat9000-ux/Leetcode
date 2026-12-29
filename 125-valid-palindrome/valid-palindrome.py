class Solution:
    def isPalindrome(self, s: str) -> bool:
        n=""
        for i in s:
            if i.isalnum():
                n+=i
        n=n.lower()
        j=-1
        for i  in range(len(n)//2):
            if n[i]==n[j]:
                j-=1
            else:
                return False
        return True

        