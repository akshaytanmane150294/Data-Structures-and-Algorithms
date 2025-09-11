
import pickle
# python obj to bytestream is serialization
# bytestrem to python obj or data structure is deserialization

Omkar = {'key' : 'Omkar', 'name' : 'Omkar Pathak', 
'age' : 21, 'pay' : 40000}
Jagdish = {'key' : 'Jagdish', 'name' : 'Jagdish Pathak',
'age' : 50, 'pay' : 50000}
 
filename = 'phoneBook.bin'
file = open(filename,'wb')
pickle.dump(Omkar, file)
file.close()

filename = 'phoneBook.bin'
filelastest = open(filename,'rb')
newdata = pickle.load(filelastest)
file.close()
print(newdata)
