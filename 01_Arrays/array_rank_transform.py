class Solution(object):
    def arrayRankTransform(self, arr):

        rank = {}
        
        sorted_arr = sorted(set(arr))

        for i, num in enumerate(sorted_arr):
            rank[num] = i + 1

        result = []

        for num in arr:
            result.append(rank[num])

        return result
