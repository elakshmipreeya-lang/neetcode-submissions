class Solution:
    def isHappy(self, n: int) -> bool:
        l=[]
        while n!=1:
            if n in l:
                return False
            l.append(n)
            total=0
            while n>0:
                digit=n%10
                total+=digit*digit
                n=n//10
            n=total
        return True