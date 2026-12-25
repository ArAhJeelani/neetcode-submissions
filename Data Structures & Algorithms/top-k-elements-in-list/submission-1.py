class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import defaultdict
        hashmap = defaultdict(int)
        list = []
        for i in range(len(nums)):
            hashmap[nums[i]] += 1
        max_freq = 0
        max_key = None
        while k > 0:
            for key, value in hashmap.items():
                if value > max_freq:
                    max_freq = value
                    max_key = key
            list.append(max_key)
            hashmap.pop(max_key)
            max_freq = 0
            max_key = None
            k-=1
        return list