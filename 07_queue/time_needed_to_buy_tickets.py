from collections import deque

class Solution(object):
    def timeRequiredToBuy(self, tickets, k):
        queue = deque()

        for i in range(len(tickets)):
            queue.append(i)

        time = 0

        while tickets[k] > 0:

            person = queue.popleft()

            tickets[person] -= 1

            time += 1

            if tickets[person] > 0:
                queue.append(person)

        return time




        
       
        