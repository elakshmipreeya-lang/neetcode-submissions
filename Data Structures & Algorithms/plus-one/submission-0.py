class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        val=0
        count=-1
        for i in digits:
            val=val*10+i
        val=val+1
        l=[]
        while val!=0:
            l.insert(0,val%10)
            val=val//10
        return l
