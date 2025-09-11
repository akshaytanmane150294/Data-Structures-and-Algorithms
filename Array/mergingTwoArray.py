


def mergeingsortedarray(num1,m,num2,n):
    p1 = m-1 #len of p1
    p2 = n-1 #len of p2
    p = m+n-1 
    # last se check ho rha hai ending index 6 phle
    while p1 >= 0 and p2 >= 0:
        if num1[p1] > num2[p2]:
            num1[p] = num1[p1]
            p1 -= 1
        else:
            num1[p] = num2[p2]
            p2 -= 1
        p -= 1
        
    while p2 >= 0:
        num1[p] = num2[p2]
        p2 -= 1
        p -=1
            
    return num1

# print(mergeingsortedarray([1,2,3,0,0,0],3,[2,5,6],3))
        
def mergetwoSortedarray(nums1,nums2):
    n = len(nums1)
    m = len(nums2)
    i = j = 0
    ans = []
    while  n > i and m > j:
        if nums1[i] < nums2[j]:
            ans.append(nums1[i])
            i += 1
        else:
            ans.append(nums2[j])
            j += 1
    
    while i < n :
        ans.append(nums1[i])
        i += 1
       
    while j < m :
        ans.append(nums2[j])
        j += 1
    return ans    
    
print(mergetwoSortedarray([1,2,3],[2,5,6]))