class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        from collections import defaultdict
        hashmaps = defaultdict(int)
        hashmapt = defaultdict(int)
        for char in s:
            hashmaps[char] += 1
        for char in t:
            hashmapt[char] += 1
        if len(s) != len(t):
            return False
        for key, values in hashmaps.items():
            if hashmaps[key] != hashmapt[key]:
             return False
            else:
             pass
        return True 