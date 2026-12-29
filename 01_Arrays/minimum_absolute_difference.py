class Solution(object):
    def minimumAbsDifference(self, arr):
        arr.sort()
        minimum = arr[-1] - arr[0]
        result = []

        for i in range(len(arr) - 1):
            diff = arr[i+1] - arr[i] 

            if diff < minimum:
                minimum = diff
                result = []
                result.append([arr[i], arr[i+1]])

            elif diff == minimum:
                result.append([arr[i], arr[i+1]])
           
        return result









        

        
        