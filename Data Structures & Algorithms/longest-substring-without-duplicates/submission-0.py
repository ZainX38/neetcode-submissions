class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        '''
        Algorithm: start at index 0 and keep going until the next number is already
        inside the array
        '''

        # set to detect duplicates
        # Use a set instead of array because when appending or deleting, an array checks
        # one by one which is O(n)
        # In a set, it's O(1) instant lookup
        charSet = set()
        l = 0
        res = 0

        for r in range(len(s)):
            # checks if duplicate
            while s[r] in charSet:
                charSet.remove(s[l])    # removes the left most character
                l += 1                  # shrink winwdow from left

            charSet.add(s[r])
            # take max value between current res and the new one 
            # r - l finds the length of the longest but as index start at 0, do +1
            res = max(res, r - l + 1)   

        return res