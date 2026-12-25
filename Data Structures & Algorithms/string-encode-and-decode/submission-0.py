class Solution:

    def encode(self, strs: List[str]) -> str:
        list = []
        for i in range(len(strs)):
            list.append(str(len(strs[i])) + "#" + strs[i])

        return "".join(list)

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            int1 = ""
            while s[i] != "#":
                int1 += s[i]
                i += 1
            i +=1
            res.append(s[i:i + int(int1)])
            i = i + int(int1)
        return res