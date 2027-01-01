# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        '''
        Another way of doing it is with BFS with a queue. Instead of recursion, it used
        iterative lookup.
        It's not better than DFS with recursion as time complexity and space complexity
        are both still the same O(N) for time and O(depth) for space.

        The idea is:
        - Start at root and a queue with the root
        - Then, check left and right and add them into the queue
        - Also remove the root from the queue as it's left and right have been added
        - Check the next first value from the queue and add its left and right
        - It will then pop this and move to the next value in the queue (which is the
        right pointer of the root)
        - It will keep doing that until it hits the base case
        - For each level, increase count +1
        '''

        # Base case
        if not root:
            return 0

        level = 0
        queue = deque([root])

        # Keep going until queue is empty, meaning all elements in tree have been seen
        while queue:
            # Go through queue and remove all elements in it
            for i in range(len(queue)):
                node = queue.popleft()  # remove node from front of the queue

                # If node has a left child, add to queue
                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

            # We have looped through one level, so increse count
            level += 1

        return level

