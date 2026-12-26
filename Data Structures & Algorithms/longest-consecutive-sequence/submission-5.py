class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        from collections import defaultdict
        hashmap = defaultdict(int)
        maxcount = 0
        currentcount = 1
        for i in range(len(nums)):
            hashmap[nums[i]] += 1
        for key in hashmap:
            if key - 1 in hashmap:
                continue
            pointer = key
            while pointer + 1 in hashmap:
                pointer = pointer + 1
                currentcount += 1
            if currentcount > maxcount:
                maxcount = currentcount
            else: 
                currentcount = 0
            currentcount = 1
        return maxcount