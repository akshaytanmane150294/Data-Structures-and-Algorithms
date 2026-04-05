

class Solution:
    def solve(self, root):
        # Base condition
        if root is None:
            return (0, 0)

        # Hypothesis
        left_inc, left_exc = self.solve(root.left)
        right_inc, right_exc = self.solve(root.right)

        # Induction

        #  If we SKIP this node → children may be robbed or not
        exclude = max(left_inc, left_exc) + max(right_inc, right_exc)
         
        
        # If we ROB this node → children must NOT be robbed
        include = root.val + left_exc + right_exc

        return (include, exclude)


    def rob(self, root) -> int:
        inc, exc = self.solve(root)
        return max(inc, exc)