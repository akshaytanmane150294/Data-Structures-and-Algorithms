
def jobSequencingProb(deadline, profit):
    n = len(deadline)
    
    jobs = [(profit[i], deadline[i]) for  i in range(n)]
    jobs.sort(key=lambda x:x[0], reverse=True)
    
    count = 0
    totalProf = 0
    slot = [0]*n
    for i in range(n):
        start = min(n, jobs[i][1])-1
        for j in range(start, -1, -1):
            if slot[j] == 0:
                slot[j] = 1
                count += 1
                totalProf += jobs[i][0]
                break
    return [count, totalProf]       
print(jobSequencingProb([2, 1, 2, 1, 1], [100, 19, 27, 25, 15]))