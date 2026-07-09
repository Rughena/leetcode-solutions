class Solution(object):
    def isAnagram(self, s, t):
        new_s = sorted(s)
        new_t = sorted(t)

        if new_s == new_t:
            return True
            
        return False