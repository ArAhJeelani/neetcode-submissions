class Solution:
    def isPalindrome(self, s: str) -> bool:
        string1 = ""
        for i in s:
            if ((ord("a") <= ord(i) and ord(i) <= ord("z")) or 
               (ord("0") <= ord(i) and ord(i) <= ord("9")) or
               (ord("A") <= ord(i) <= ord("Z"))): 
               string1+=i.lower()
            else:
               continue
            
        return string1 == string1[::-1]