class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []

        for i in range(len(nums)):
            l, r = i + 1, len(nums) - 1

            # 1. Check duplicates
            # If number before == number now, skip
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            while l < r:
                possible = nums[i] + nums[l] + nums[r]

                if possible == 0:
                    result.append([nums[i], nums[l], nums[r]])
                    l += 1
                    r -= 1

                    # 2. Check duplicates
                    # After a match, if the number for 'l' pointer is same as before,
                    # then skip it
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1

                elif possible > 0:
                    r -= 1
                
                else:
                    l += 1

        return result