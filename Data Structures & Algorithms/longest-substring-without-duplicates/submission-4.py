class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        st = set()
        longest = 0
        
        
        for right, char in enumerate(s):
            while char in st:
                st.remove(s[left])
                left += 1
                
            st.add(char)
            longest = max(longest,right - left + 1)

        return longest
        
        
