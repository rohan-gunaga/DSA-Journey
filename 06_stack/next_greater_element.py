class Solution(object):
    def nextGreaterElement(self, nums1, nums2):

        stack = []
        next_greater = {}

        for num in nums2:
            while stack and stack[-1] < num:
                smaller = stack.pop()
                next_greater[smaller] = num

            stack.append(num)

        
        while stack:
            next_greater[stack.pop()] = -1

        answer = []

        for num in nums1:
            answer.append(next_greater[num])

        return answer




        