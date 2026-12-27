class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        Numset = set(nums)
        longest = 0

        for n in Numset:
            if (n-1) not in Numset:
                length = 1
                while (n+length) in Numset:
                    length+=1
                longest = max(length, longest)
        return longest