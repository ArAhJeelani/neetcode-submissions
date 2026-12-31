class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        output = []
        nums.sort()

        for i, a in enumerate(nums):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            l, r = i+1, len(nums) -1
            while l < r:
                sum = nums[l] + nums[r] + a
                if sum > 0:
                    r-=1
                elif sum < 0:
                    l+=1
                else:
                    output.append([a, nums[l], nums[r]])
                    l+=1
                    while nums[l] == nums[l-1] and r > l:
                        l+=1
        return output

        