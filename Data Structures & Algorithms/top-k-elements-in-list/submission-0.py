class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        list = []
        from collections import defaultdict
        hashmap = defaultdict(int)
        for i in range (len(nums)):
            hashmap[nums[i]] += 1
        current_max = (next(iter(hashmap)))

        while k > 0:
            for key, values in hashmap.items():
                if values >= hashmap[current_max]:
                   current_max = key
            else:
                pass
            list.append(current_max)
            hashmap.pop(current_max)
            if not hashmap:
                break
            current_max = (next(iter(hashmap)))
            k-=1
        return list
        