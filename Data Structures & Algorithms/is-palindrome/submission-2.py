class Solution:
    def isPalindrome(self, s: str) -> bool:

        def alphanum(c):
            return (((ord("a") <= ord(c) and ord(c) <= ord("z")) or 
               (ord("0") <= ord(c) and ord(c) <= ord("9")) or
               (ord("A") <= ord(c) <= ord("Z"))))


        l = 0
        r = len(s) - 1


        while r > l:
            while l < r and not alphanum(s[l]):
                l+=1
            while l < r and not alphanum(s[r]):
                r-=1
            if s[r].lower() != s[l].lower():
                return False
            l +=1
            r-=1
        return True
        