class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = {}  # task --> count

        for t in tasks:
            if t in count:
                count[t] += 1
            else:
                count[t] = 1

        maxHeap = []
        for cnt in count.values():
            maxHeap.append(-cnt)

        heapq.heapify(maxHeap)

        queue = deque()
        time = 0

        while maxHeap or queue:
            time += 1

            if maxHeap:
                front = heapq.heappop(maxHeap)
                front += 1

                if front != 0:
                    queue.append([front, time + n])

            if queue and queue[0][1] == time:
                nxt = queue.popleft()[0]
                heapq.heappush(maxHeap, nxt)

        return time

            

