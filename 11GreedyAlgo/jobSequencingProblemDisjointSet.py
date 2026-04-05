
class DisjointSet:
    def __init__(self, n):
        self.parent = list(range(n+1))
    
    def find(self, s):
        if s == self.parent[s]:
            return s
        self.parent[s] = self.find(self.parent[s])
        return self.parent[s]
    
    def union(self, u, v):
        self.parent[v] = u

def jobsequencingProb(id, deadline, profit):
    n = len(id)
    ans = [0, 0]
    
    jobs = [(profit[i], deadline[i]) for i in range(n)]
    jobs.sort(reverse=True)
    
    maxDeadline = max(deadline)
    
    # create a disjoint set of d nodes
    ds = DisjointSet(maxDeadline)
    for i in range(n):
        # Find the maximum available free slot for
        # this job (corresponding to its deadline)
        slots = ds.find(jobs[i][1])
        
        # If maximum available free slot is greater
        # than 0, then free slot available
        if slots > 0:
            
            # update greatest free slot.
            ds.union(ds.find(slots - 1), slots)
            ans[1] += jobs[i][0]
            ans[0] += 1
    return ans
 
print(jobsequencingProb([1, 2, 3, 4, 5],[2, 1, 2, 1, 1],[100, 19, 27, 25, 15]))