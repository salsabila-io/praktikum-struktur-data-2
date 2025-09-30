class Stack:
    def __init__(self):
        self._data = list()

    def isEmpty(self):
        return len(self._data) == 0

    def __len__(self):
        return len(self._data)

    def peek(self):
        if self.isEmpty():
            raise Exception('Stack kosong. Tidak ada data top.')
        else:
             return self._data[-1]

    def pop(self):
        if self.isEmpty():
            raise Exception('Stack kosong. Tidak ada data yang dapat di pop')
        else:
            return self._data.pop()

    def push(self, data):
        self._data.append(data)

    def printData(self):
        for item in self._data:
            print(item)

    def deleteAll(self):                    # def deleteAll(self):         klo pakek ini hasil stacknya 10, enggga kosong                                                
        while not self.isEmpty():           # for item in self._data:      karena dia ngehapus isi list sambil melakukan perulangan atas list yang sama. 
            self._data.pop()                # self._data.pop()             Itu bikin loop-nya nggak sempat menghapus semua elemen — akhirnya sisa 1 elemen terakhir (10).

mystack = Stack()
mystack.push(10)
mystack.push(21)
mystack.push(32)

print(f'Total data ={mystack.__len__()}')
print(f'Elemen TOP ={mystack.peek()}')
print()

print('Data dalam Stack :')
mystack.printData()

print()
print('Hapus Data')
mystack.pop()
print('Data dalam Stack:')
mystack.printData()

print('Hapus Seluruh Data')
mystack.deleteAll()
if mystack.isEmpty():
    print('Stack Kosong')
else:
    print('Data dalam Stack:')
    mystack.printData()