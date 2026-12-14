class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}

        for i in range(len(nums)):
            possible_num = target - nums[i]

            if possible_num in map:
                return [map[possible_num], i]

            map[nums[i]] = i