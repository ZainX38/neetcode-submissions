class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l, r = 0, len(numbers) - 1
        result = []

        while r > l:
            possible_result = numbers[l] + numbers[r]
            if  possible_result == target:
                return [l+1, r+1]

            elif possible_result < target:
                l += 1

            else:
                r -= 1

        return result

        


            


