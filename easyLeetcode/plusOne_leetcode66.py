import functools

def plusOne(digits):
        for i in range(len(digits)-1,-1,-1):
                if digits[i] == 9:
                       digits[i] = 0
                else:
                       digits[i] = digits[i] + 1
                       return digits
        return [1] + digits
print(plusOne([9]))

# import functools
# class Solution:
#     def plusOne(self, digits: List[int]) -> List[int]:
#         obj = functools.reduce(lambda x,y: str(x)+str(y),digits)
#         result = int(obj)+1
#         newresult = [int(n) for n in str(result)]
#         return newresult