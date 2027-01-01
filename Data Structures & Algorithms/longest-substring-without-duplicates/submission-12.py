class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxcount = 0
        substring = ""
        l = 0
        r = 0
        while r < len(s):
            if s[r] not in substring:
                substring+=s[r]
                maxcount = max(len(substring), maxcount)
                r+=1
            else:
                while s[r] in substring:
                    l+=1
                    substring = s[l:r]
                substring+=s[r]
                r+=1
        return maxcount