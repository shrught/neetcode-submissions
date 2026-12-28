class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        c_set = set()
        l = 0
        maxLen = 0

        for r in range(len(s)):
            
            while s[r] in c_set:
                c_set.remove(s[l])
                l += 1
            c_set.add(s[r])
            cur_len = r - l + 1
            maxLen = max(maxLen, cur_len)
        
        return maxLen