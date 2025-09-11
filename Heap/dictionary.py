

# Dictionary in python is key-value pair and orderd and mutable it can be changed.
# if key is not present in dictionary it returns keyerror
aks = dict()
aks ={'akshay':1234,'avinash':456,'gulshan':786,'shubham':420,}
del aks['shubham']
print(aks)

aks.pop('gulshan')
print(aks)

lst = aks.copy()
print(lst.clear())

# Dictionary Comprehesion
mydict = {x: x*x for x in range(7)}
print(mydict)

mylist = ['akshay','gulshan','avinash','shubham']
mylasts = {key : None for key in mylist}
print(mylasts)