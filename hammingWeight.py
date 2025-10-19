class Solution:
    def hammingWeight(self, n: int) -> int:
        c=0
        while n!=0:
            if n%2!=1:
                n//=2
                continue
            if n%2==1:
                n//=2
                c+=1
        return c
