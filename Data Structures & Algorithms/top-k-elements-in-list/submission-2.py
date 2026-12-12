class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}     # number --> count (number of ocurrences)

        # fill in count for each number
        for num in nums:
            if num in counts:
                counts[num] += 1
            else:
                counts[num] = 1

        buckets = []
        # fill in the bucket with empty arrays, with max size = len(nums)+1
        # len(nums)+1 to deal with case where every element in nums was the same number
        for _ in range(len(nums) + 1):
            buckets.append([])

        for num in counts:
            num_index = counts[num]
            # append number to buckets empty array at the index = to its count number
            buckets[num_index].append(num)


        result = []
        for count in range(len(buckets) - 1, 0, -1):     # start from highest position
            for num in buckets[count]:
                result.append(num)

            if len(result) == k:
                return result
        
