class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        num=sorted(nums)
        length=len(nums)
        res=[]

        for i,a in enumerate(num):
            if i>0 and a==num[i-1]:
                continue

            j,k=i+1,length-1
            while(j<k):
                sum3=a+num[j]+num[k]

                if sum3>0:
                    k-=1
                elif sum3<0:
                    j+=1
                else:
                    res.append([num[i],num[j],num[k]])
                    j+=1
                    k-=1
                    while(num[j]==num[j-1] and j<k):
                        j+=1
                    while(num[k]==num[k+1] and j<k):
                        k-=1
                     


        return res