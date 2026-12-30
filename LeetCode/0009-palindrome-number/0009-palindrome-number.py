class Solution:
    def isPalindrome(self, x: int) -> bool:
        result=""
        s=str(x)
        for i in s:
            result=i+result
        if s==result:
            return True
        else:
            return False