class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}
        for i, num in enumerate(nums):
            hashmap[num] = i
        for i in range(len(nums)):
            if target - nums[i] in hashmap and i != hashmap[target-nums[i]]:
                return [i, hashmap[target-nums[i]]]