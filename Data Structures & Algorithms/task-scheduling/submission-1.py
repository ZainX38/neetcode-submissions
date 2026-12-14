class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # hashmap that matches task --> count
        # loop through count and store into an array and transform into maxHeap
        # maxHeap has greatest value in front
        # get greatest value and move to queue with new count and time for next run
        # if time == time of front of queue, then push into maxHeap again

        count = {}  # task --> count

        for task in tasks:
            if task in count:
                count[task] += 1
            else:
                count[task] = 1

        maxHeap = []
        for cnt in count.values():
            maxHeap.append(-cnt)

        heapq.heapify(maxHeap)

        time = 0
        queue = deque()

        while maxHeap or queue:
            time += 1

            if maxHeap:
                front = heapq.heappop(maxHeap)
                front += 1

                if front != 0:
                    queue.append([front, time + n])

            if queue and queue[0][1] == time:
                cnt = queue.popleft()[0]
                heapq.heappush(maxHeap, cnt)

        return time