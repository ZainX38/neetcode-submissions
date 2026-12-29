class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        '''
        Keywords: 
        "Next warmer day" = next greater element
        Whenever it's about "next greater" or "next smaller" = monotonic stack

        Method:
        One method to do this is doing a double loop to find a number greater than 
        current one but this would have a time complexity of O(n^2)

        The constraint is n ≤ 10⁵: O(n²) is 10¹⁰ operations, which is far too slow. 
        You need O(n) or O(n log n).

        The efficient method is by using a monotonic stack:
        - keep a waiting list of days that haven't found a warmer day yet
        - when a new day arrives, if it's warmer than top of stack, record answer
        and remove it
        - then check next day in the list, and keep going
        - then add the new day to the list, because it's now waiting too

        Why a stack?
        As we keep storing items into stack, they will be always stored in decreasing
        order. If a warmer day was sitting above a colder one, the colder one would have
        already been answered and removed. So the top is always the coldest day
        still waiting. This is the meaning of monotonic
        '''

        res = [0] * len(temperatures)   # default 0, and res is always equal to len(temp) 
        stack = []                      # indices of days still waiting

        for i, temp in enumerate(temperatures):
            # Check if new temp is greater (warmer) than temp at top of stack
            # stack[-1] gets the top of the stack which is just the index of the temp in
            # temperatures
            while stack and temp > temperatures[stack[-1]]:
                prev = stack.pop()      # get index of the temp at top of stack
                res[prev] = i - prev    # access res at index prev, and add days waited

            # runs for every day after the while loop
            stack.append(i)

        return res

            




            