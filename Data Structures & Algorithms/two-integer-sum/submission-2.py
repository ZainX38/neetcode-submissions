class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}    # number --> index
        result = []

        for i in range(len(nums)):
            possible_result = target - nums[i]

            if possible_result in map:
                return [map[possible_result], i]

            map[nums[i]] = i

        return []
