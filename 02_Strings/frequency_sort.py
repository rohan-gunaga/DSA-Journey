class Solution(object):
    def frequencySort(self, s):

        frequency = {}

        for char in s:
            frequency[char] = frequency.get(char, 0) + 1

        result = ""

        sorted_items = sorted(
            frequency.items(),
            key=lambda x: x[1],
            reverse=True
        )

        for char, count in sorted_items:
            result += char * count

        return result






        