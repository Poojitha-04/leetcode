class Solution:
    def replaceDigits(self, s: str) -> str:
        res=''
        temp=''
        for c in s:
            if c.isalpha():
                res+=c
                temp=c
            else:
                res+=chr(ord(temp) + int(c))
        return res
        