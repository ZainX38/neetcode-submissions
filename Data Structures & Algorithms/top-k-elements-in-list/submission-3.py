class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = {}    # num --> count

        for num in nums:
            if num in map:
                map[num] += 1
            else:
                map[num] = 1

        buckets = []
        for _ in range(len(nums) + 1):
            buckets.append([])

        for num in map:
            count = map[num]
            buckets[count].append(num)

        result = []
        for count in range(len(buckets) - 1, 0, -1):
            for num in buckets[count]:
                result.append(num)

                if len(result) == k:
                    return result

