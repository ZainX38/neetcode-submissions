class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}    # number --> index
        result = []

        for i in range(len(nums)):
            possible_result = target - nums[i]

            if possible_result in map:
                result.append(map[possible_result])
                result.append(i)

            else:
                map[nums[i]] = i

        return result
