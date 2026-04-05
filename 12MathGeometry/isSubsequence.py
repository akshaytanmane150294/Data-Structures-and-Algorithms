class Solution:
    def solve(self, sarr, tarr):
        if len(tarr) == 0:
            return
        val = tarr[-1]
        tarr.pop()
        if sarr:
            if val == sarr[-1]:
                sarr.pop()
        self.solve(sarr, tarr)
        return True if len(sarr) == 0 else False 

    def isSubsequence(self, s: str, t: str) -> bool:
        if len(s) == 0:
            return True
        if len(t) == 0:
            return False

        arr1 = list(s)
        arr2 = list(t)
        return self.solve(arr1,arr2)