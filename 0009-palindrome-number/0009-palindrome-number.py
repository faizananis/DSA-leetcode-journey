class Solution:
    def isPalindrome(self, x: int) -> bool:
        n=x
        rev=0
        if x<0:
            return False
        while n:
            rev*=10
            rev+=n%10
            n//=10
        return rev==x