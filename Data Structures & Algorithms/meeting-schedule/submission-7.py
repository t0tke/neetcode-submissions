class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if not intervals:
            return True

        intervals.sort(key=lambda x: x.start)

        prev_e = intervals[0].end

        for i in range(1, len(intervals)):
            s = intervals[i].start
            e = intervals[i].end

            if prev_e > s:
                return False

            prev_e = e

        return True