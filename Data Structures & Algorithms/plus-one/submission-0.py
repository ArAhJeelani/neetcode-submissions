class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        output = []
        check = 0
        for i in range(len(digits)-1, -1, -1):
            if check == 1:
                output.append(digits[i])
            elif digits[0] == 9 and i == 0 and check == 0:
                output.append(0)
                output.append(1)
            elif digits[i] == 9:
                output.append(0)
            else:
                output.append(digits[i] + 1)
                check = 1
        return output[::-1]

        