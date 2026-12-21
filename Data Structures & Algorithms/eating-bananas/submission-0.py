class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        '''
        The idea is to binary search k (the rate). The rate will always be from
        1 to the max value of piles, so instead of doing linear search, binary search
        is more efficient
        '''

        # Time complexity: O(n * log (max(piles)))
        # we loop over n piles, and the binary search is done from 1 to max(piles)
        # Space complexity: O(1)    

        l, r = 1, max(piles)
        # start with max(piles) as this will always work, in case no solution is found
        result = r      

        while l <= r:
            k = (l + r) // 2
            hours = 0

            for pile in piles:
                # math.ceil rounds up
                # to round up without importing: (pile + k - 1) // k
                hours += math.ceil(pile / k)

            if hours <= h:
                result = k
                r = k - 1   # check if there's any speed lower than this that works
            
            else:
                l = k + 1   # speed k is too slow, so try a faster speed

        return result
