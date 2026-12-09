class Solution(object):
    def smallerNumbersThanCurrent(self, nums):

        answer = []

        for num in nums:
            count = 0

            for other in nums:
                if other < num:
                    count += 1

            answer.append(count)

        return answer




    