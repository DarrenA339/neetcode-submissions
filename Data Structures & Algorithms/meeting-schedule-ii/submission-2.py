"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        s = []
        e = []
        res, count, e_count, s_count = 0, 0, 0, 0
        for intv in intervals:
            s.append(intv.start)
            e.append(intv.end)
        e.sort()
        s.sort()

        while s_count < len(s):
            if s[s_count] < e[e_count]:
                count += 1
                s_count += 1
                res = max(count, res)
            else:
                count -= 1
                e_count += 1
            
        return res