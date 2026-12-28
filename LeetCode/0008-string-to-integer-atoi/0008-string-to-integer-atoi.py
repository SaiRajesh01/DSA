class Solution:
    def myAtoi(self, s: str) -> int:
        res=0
        i=0;n=len(s);res=0;sign=1
        while i<n and s[i]==" ":
            i+=1
        if i<n and (s[i]=="-" or s[i]=="+"):
            if s[i]=="-":
                sign=-1
            i+=1
        while i<n and s[i].isdigit():
            digit=int(s[i])
            res=res*10+digit
            i+=1
        res=res*sign
        if res<-2**31:
            return -2**31
        if res>2**31-1:
            return 2**31-1
        return res