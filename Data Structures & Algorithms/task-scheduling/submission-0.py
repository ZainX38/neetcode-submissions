class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = {}  # task --> count

        # fill count hashmap with task: taskCount
        for task in tasks:
            if task in count:
                count[task] += 1
            else:
                count[task] = 1

        # maxHeap which always points to the greatest value at the top
        # python doesn't have maxHeap, only minHeap, so to get around this,
        # make the result negative, so the supposed biggest is smallest
        # This only creates an array though
        maxHeap = []

        for cnt in count.values():
            maxHeap.append(-cnt)

        # rearranges maxHeap in heap order (biggest at top, but in this case smallest)
        heapq.heapify(maxHeap)  

        time = 0
        queue = deque() # queue of tasks cooling down

        # keep going while there are tasks waiting or cooling down
        while maxHeap or queue:
            time += 1

            # run task with most runs left, if any are ready
            if maxHeap:
                # pops 1st value from maxHeap (biggest value)
                # +1 because it's negative: -3 + 1 = -2
                cnt = heapq.heappop(maxHeap) + 1

                if cnt != 0: # still has runs left
                    ready_at = time + n
                # add the count of how many more runs left and also when it can run next
                    queue.append([cnt, ready_at])   

            # if queue is not empty and the wait time is over, then, run:
            if queue and queue[0][1] == time:
                front_ticket = queue[0] # gets 1st element in queue
                queue.popleft() # takes the first element in queue e.g. [-2, 3]
                
                # queue.popleft()[0], the [0] gets the cnt, in this example, -2
                # it gets pushed back to the maxHeap
                heapq.heappush(maxHeap, front_ticket[0])

        return time
