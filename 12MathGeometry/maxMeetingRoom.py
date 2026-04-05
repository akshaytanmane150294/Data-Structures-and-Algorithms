def maxMeetings(N, start,end) :
        # code here
        meetings = []
        for i in range(N):
            meetings.append((i+1, start[i], end[i]))
        
        meetings.sort(key=lambda x:x[2])
        res = []
        res.append(meetings[0][0])
        last_end = meetings[0][2]   # phla meeting end
        
        for i in range(1, len(meetings)):
            if meetings[i][1] > last_end:
                res.append(meetings[i][0])
                last_end = meetings[i][2]
        return res
    
print(maxMeetings(6, [1,3,0,5,8,5], [2,4,6,7,9,9] ))