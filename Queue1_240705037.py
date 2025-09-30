class Queue:
    def __init__(self):
        self._qlist = list()

    def isEmpty(self):
        return len(self) == 0

    def __len__(self):
        return len(self._qlist)

    def enqueue(self, data):
        self._qlist.append(data)

    def dequeue(self):
        if self.isEmpty():
            print('Queue kosong. Tidak ada data yang dapat di dequeue')
        else:
            return self._qlist.pop(0)

    def display(self):
        if self.isEmpty():
            print('Queue kosong. Tidak ada data yang dapat ditampilkan')
        else:
            for item in self._qlist:
                print(item, end=' ')

    def DeleteAll(self):
        while not self.isEmpty():
            self.dequeue()

# create Queue
myQueue = Queue()
cek = True
while cek:
    print()
    print('--- Masukkan Pilihan anda ---')
    print('1. Tambah Elemen pada Queue')
    print('2. Tampil Elemen dalam Queue')
    print('3. Hapus Elemen dalam Queue')
    print('4. Hapus Seluruh data dalam Queue')
    print('-----------------------------')
    print('0. Keluar')
    print()
    
    pil = int(input('-Masukkan pilihan anda- : '))
    
    if pil == 1:
        jum = int(input('Masukkan jumlah data yang ingin diinputkan : '))
        if jum > 0:
            i = 1
            while i <= jum:
                data = input('Masukkan data yang ingin diinput : ')
                myQueue.enqueue(data)
                i += 1
        else:
            print('Jumlah data minimal 1 !!!')
            
    elif pil == 2:
        print('Isi Queue : ')       
        myQueue.display()
       
    elif pil == 3:
        myQueue.dequeue()

    elif pil == 4:
        myQueue.DeleteAll()
        print('Seluruh data telah dihapus')

    elif pil == 0:
        print('Bye troopers... \n')
        pil = False         
        break
    else:
        print('Pilihan tidak ada')
