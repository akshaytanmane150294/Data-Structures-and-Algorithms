class Solution:
    def isValid(self, substr):
        # No leading zero 
        if len(substr) > 1 and substr[0] == '0':
            return False
        # range me hai
        return 0 <= int(substr) <= 255

    def solve(self, s, idx, dots, output, ans):
        if len(s) == idx and dots == 4:
            ans.append('.'.join(list(output)))
            return
        
        if dots > 4:
            return
        # only 3 digit 0 se 255 
        for i in range(1,4):
            # string se bhar index
            if idx + i >  len(s):
                break

            substr = s[idx:idx+i]
            if self.isValid(substr):
                output.append(substr)
                self.solve(s, idx+i, dots+1, output, ans)
                output.pop()
        return ans
    def restoreIpAddresses(self, s: str):
        return self.solve(s, 0,0,[],[])