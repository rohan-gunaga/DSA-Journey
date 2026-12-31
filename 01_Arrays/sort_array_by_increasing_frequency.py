class Solution(object):
    def frequencySort(self, nums):

        frequency = {}

        for num in nums:
            if num in frequency:
                frequency[num] = frequency[num] + 1
            else:
                frequency[num] = 1

        ordered = sorted(frequency.keys(), key=lambda num:(frequency[num], -num))

        result = []

        for num in ordered:
            result.extend([num] * frequency[num])

        return result

        





        