class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)
        best_rate = r
        
        while l <= r:
            k = (l + r) // 2
            hours = 0

            for pile in piles:
                hours += math.ceil(pile / k)

            if hours > h:
                l = k + 1

            else:
                r = k - 1
                best_rate = k

        return best_rate

