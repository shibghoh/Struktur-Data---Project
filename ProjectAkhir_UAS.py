class PriorityQueueBase():
    class _Item():
        __slots__ = ('_key', '_id','_nama', '_Kategori', '_estimasi_biaya', '_total_aspirasi')

        def __init__(self, k, id, nama, kategori, estimasi_biaya, total_aspirasi):
            self._key = float(k)
            self._id  = id
            self._nama = nama
            self._Kategori = kategori
            self._estimasi_biaya = estimasi_biaya
            self._total_aspirasi = total_aspirasi

        def __lt__(self, other):
            return self._key < other._key

        def __gt__(self, other):
            return self._key > other._key

    def is_empty(self):
        return len(self) == 0

class HeapPriorityQueu(PriorityQueueBase):
  def __init__(self):
    self._data = []

  def __len__(self):
    return len(self._data)

  def parent(self, j):
    return(j-1)//2

  def left_child(self, j):
    return 2*j + 1

  def right_child(self, j):
    return 2*j + 2

  def swap(self, i, j):
    self._data[i], self._data[j] = self._data[j], self._data[i]

  def _upheap(self, j):
    parent = self.parent(j)
    if j > 0 and self._data[j] > self._data[parent]:
      self.swap(j, parent)
      self._upheap(parent)

  def _downheap(self, j):
    if self.has_left(j):
        left_idx = self.left_child(j)
        large_child_idx = left_idx

        if self.has_right(j):
            right_idx = self.right_child(j)
            if self._data[right_idx] > self._data[left_idx]:
                large_child_idx = right_idx

        if self._data[large_child_idx] > self._data[j]:
            self.swap(j, large_child_idx)
            self._downheap(large_child_idx)

  def add(self, key, id, nama , kategori, estimasi_biaya, total_aspirasi):
    self._data.append(self._Item(key, id, nama, kategori, estimasi_biaya, total_aspirasi))
    self._upheap(len(self._data) - 1)

  def max(self):
    if self.is_empty():
        raise Exception("Belum ada data yang terisi.")
    item = self._data[0]
    return {
        'prioritas': item._key,
        'id': item._id,
        'nama': item._nama,
        'kategori': item._Kategori,
        'estimasi_biaya': item._estimasi_biaya,
        'total_aspirasi': item._total_aspirasi
    }

  def remove_max(self):
    if self.is_empty():
        raise Exception("Belum ada data yang terisi.")
    self.swap(0, len(self._data) - 1)
    item = self._data.pop()

    self._downheap(0)
    return {
        'prioritas': item._key,
        'id': item._id,
        'nama': item._nama,
        'kategori': item._Kategori,
        'estimasi_biaya': item._estimasi_biaya,
        'total_aspirasi': item._total_aspirasi
    }

  def has_left(self, j):
    return self.left_child(j) < len(self._data)

  def has_right(self, j):
    return self.right_child(j) < len(self._data)

  def is_empty(self):
    return len(self._data) == 0

  def hitungPrioritas(self, aspirasi, estimasi_biaya, dana_tersedia):
    prioritas = (aspirasi * 0.60) + (estimasi_biaya * 0.40)

    if estimasi_biaya > dana_tersedia:
      prioritas = prioritas * 0.50

    return prioritas

  def tampil(self):
    if self.is_empty():
      print("Belum ada data yang terisi")
      return
    
    temp = HeapPriorityQueu()
    for item in self._data:
      temp._data.append(self._Item(item._key, item._id, item._nama, item._Kategori, item._estimasi_biaya, item._total_aspirasi))
    
    print(f"\n| \tID\t | \tNama\t | \tPrioritas\t | \tKategori\t | \tEstimasi Biaya\t | \tTotal Aspirasi\t |")
    while not temp._data.is_empty():
      item = temp.remove_max()
      # print(f"| \t{item._id}\t | \t{item._nama}\t | \t{item._key}\t | \t{item._Kategori}\t | \t{item._estimasi_biaya}\t | \tRp. {item._estimasi_biaya}\t | \t{item._total_aspirasi}\t |")
      print(f"\nID        : {item._id}")
      print(f"Nama      : {item._nama}")
      print(f"Prioritas : {item._key}")
      print(f"Kategori  : {item._Kategori}")
      print(f"Estimasi  : Rp {item._estimasi_biaya}")
      print(f"Aspirasi  : {item._total_aspirasi}")

hpq = HeapPriorityQueu()

total_dana = 1000000000
id = 1

while True:
    print("=====================================================")
    print(f"Dana Tersedia: {total_dana:.2f}")
    print("=====================================================")
    print(f"Prioritas Tertinggi: {hpq.max()['prioritas'] if not hpq.is_empty() else '-' }")
    print(f"Nama Project: {hpq.max()['nama'] if not hpq.is_empty() else '-' }")
    print("=====================================================")
    print("\nMenu:")
    print("1. Buat data baru")
    print("2. Tampilkan data")
    print("3. Update data")
    print("4. Hapus data")
    print("5. Exit")
    inputPilihan = input("> ")

    match inputPilihan:
      case "1":
        nama = input("\nNama project: ")
        kategori = input("Kategori: ")
        estimasi_biaya = float(input("Estimasi Biaya: Rp "))
        total_aspirasi = int(input("Total Aspirasi: "))
        prioritas = hpq.hitungPrioritas(total_aspirasi, estimasi_biaya, total_dana)

        hpq.add(prioritas, id, nama, kategori, estimasi_biaya, total_aspirasi)
        id += 1

      case "2":
        print("\n1. Lihat Prioritas Tertinggi")
        print("2. Tampilkan Semua Data")
        subPilihan = input("> ")

        if subPilihan == "1":
          if hpq.is_empty():
            print("\nBelum ada data yang terisi.")
          else:
            data_max = hpq.max()
            print(f"ID        : {data_max['id']}")
            print(f"Prioritas : {data_max['prioritas']}")
            print(f"Kategori  : {data_max['kategori']}")
            print(f"Estimasi  : Rp {data_max['estimasi_biaya']}")
            print(f"Aspirasi  : {data_max['total_aspirasi']}")

        elif subPilihan == "2":
          if hpq.is_empty():
            print("\nBelum ada data yang terisi.")
          else:
            print("\nData dalam antrian prioritas:")
            hpq.tampil()

      case "3":
        if hpq.is_empty():
          print("\nBelum ada data yang terisi.")
        else:
          print(f"\n=== Semua Data ===")
          hpq.tampil()

          try:
              id_edit = int(input("\nMasukkan ID project yang ingin diupdate: "))
              index_edit = -1
              for i in range(len(hpq._data)):
                  if hpq._data[i]._id == id_edit:
                    index_edit = i
                    break

              if index_edit != -1:
                item = hpq._data[i]
                print(f"\nData ID            : {item._id}")
                print(f"1. Prioritas       : {item._key}")
                print(f"2. Kategori        : {item._Kategori}")
                print(f"3. Estimasi Biaya  : Rp {item._estimasi_biaya}")
                print(f"4. Total Aspirasi  : {item._total_aspirasi}")

                pilihan_edit = input("\nPilih data yang ingin diupdate (1-4): ")

                if (pilihan_edit == "1"):
                  new_prioritas = float(input("Masukkan prioritas baru: "))
                  hpq._data[i]._key = new_prioritas
                elif (pilihan_edit == "2"):
                  new_kategori = input("Masukkan kategori baru: ")
                  hpq._data[i]._Kategori = new_kategori
                elif (pilihan_edit == "3"):
                  new_estimasi = float(input("Masukkan estimasi biaya baru: Rp "))
                  hpq._data[i]._estimasi_biaya = new_estimasi
                elif (pilihan_edit == "4"):
                    new_aspirasi = int(input("Masukkan total aspirasi baru: "))
                    hpq._data[i]._total_aspirasi = new_aspirasi
                else:
                  print("\nPilihan tidak valid.")
                  continue

                hpq._upheap(index_edit)
                hpq._downheap(index_edit)
              else:
                print("\nID project tidak ditemukan.")
          except ValueError:
            print("\nInput tidak valid!!")

      case "4":
        if hpq.is_empty():
          print("\nBelum ada data yang terisi.")

        else:
           print(f"\n=== Semua Data ===")
           hpq.tampil()

        try:
          id_hapus = int(input("\nMasukkan ID project yang ingin dihapus: "))
          index_hapus = -1

          for i in range(len(hpq._data)):
            if hpq._data[i]._id == id_hapus:
              index_hapus = i
              break

          if index_hapus != -1:
            if index_hapus == len(hpq._data) - 1:
                hpq._data.pop()
            else:
              hpq.swap(index_hapus, len(hpq._data) - 1)
              hpq._data.pop()
              if index_hapus < len(hpq._data):
                hpq._upheap(index_hapus)
                hpq._downheap(index_hapus)
          else:
            print("\nID project tidak ditemukan.")

        except ValueError:
          print("\nInput tidak valid!!")

      case "5":
        print("\nKeluar dari program.")
        # break
        exit()
      case _:
        print("\nPilihan tidak valid. Silakan coba lagi.")