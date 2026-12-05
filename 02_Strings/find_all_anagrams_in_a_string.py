class Solution(object):
    def findAnagrams(self, s, p):

        if len(p) > len(s):
            return []

        s_count = {}
        p_count = {}

        for char in p: 
            p_count[char] = p_count.get(char, 0) + 1

        result = []
        left = 0
        window_size = len(p)

        for right in range(len(s)):

            s_count[s[right]] = s_count.get(s[right], 0) + 1

            if right - left + 1 > window_size:

                s_count[s[left]] -= 1

                if s_count[s[left]] == 0:
                    del s_count[s[left]]

                left += 1

            if s_count == p_count:
                result.append(left)

        return result
        
