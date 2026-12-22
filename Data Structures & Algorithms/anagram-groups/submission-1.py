class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        from collections import defaultdict
        hashmap = defaultdict(list)
        list1 = []
        for i in range(len(strs)):
            hashmap["".join(sorted(strs[i]))].append(strs[i])
        for values in hashmap.values():
            list1.append(values)
        return list1


            
