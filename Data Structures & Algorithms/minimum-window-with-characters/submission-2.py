class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""

        countT, countWindow = {}, {}

        for c in t:
            countT[c] = countT.get(c, 0) + 1
        
        have, need = 0, len(countT)

        l = 0
        res = [-1, -1]
        resLength = float("infinity")

        for r in range(len(s)):
            countWindow[s[r]] = 1 + countWindow.get(s[r], 0)

            if s[r] in countT and countWindow[s[r]] == countT[s[r]]:
                have += 1
            
            while have == need:
                if (r - l + 1) < resLength:
                    res = [l, r]
                    resLength = (r - l + 1)
                countWindow[s[l]] -= 1
                if s[l] in countT and countWindow[s[l]] < countT[s[l]]:
                    have -= 1
                l += 1

        l, r = res
        
        return s[l:r + 1] if resLength != float("infinity") else ""
                

        


        