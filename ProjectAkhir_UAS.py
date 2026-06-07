class array:
    def __init__(self):
        self.size = 1
        self.elemen = 0
        self.array = [None] * self.size

    def append(self, value):
        if (self.elemen == self.size):
            self.size *= 2
            self.arrbaru = [None] * self.size

            for i in range(self.elemen):
                self.arrbaru[i] = self.array[i]
            self.array = self.arrbaru

        self.array[self.elemen] = value
        self.elemen += 1

    def pop(self):
      if self.elemen == 0:
        raise IndexError("Array kosong!")
      else:
        self.elemen -= 1
        return self.array[self.elemen]

    def __len__(self):
        return self.elemen

    def __getitem__(self, indeks):
        if not (0 <= indeks < self.elemen):
            raise IndexError("Indeks di luar jangkauan array!")
        return self.array[indeks]

    def __setitem__(self, indeks, nilai_baru):
        if not (0 <= indeks < self.elemen):
            raise IndexError("Indeks di luar jangkauan array!")
        self.array[indeks] = nilai_baru

    def is_empty(self):
        return len(self) == 0

class data:
  def __init__(self, data):
    self.data = data

class HeapPriorityQueu:
  class item:

    def __init__(self, skor, id, nama, urgensi, kepentingan, estimasi_biaya, keuntungan_jangka_panjang, opportunity_cost, kemampuan_finansial, kategori):
        self._skor = float(skor)
        self._id  = id
        self._nama = nama
        self._Urgensi = int(urgensi)
        self._total_aspirasi = int(kepentingan)
        self._keuntungan_jangka_panjang = int(keuntungan_jangka_panjang)
        self._opportunity_cost = int(opportunity_cost)
        self._estimasi_biaya = estimasi_biaya
        self._kemampuan_finansial = kemampuan_finansial
        self._kategori = kategori
  def __init__(self):
    self._data = array()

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
    if j > 0 and self._data[j]._skor > self._data[parent]._skor:
      self.swap(j, parent)
      self._upheap(parent)

  def _downheap(self, j):
    if self.has_left(j):
        left_idx = self.left_child(j)
        large_child_idx = left_idx

        if self.has_right(j):
            right_idx = self.right_child(j)
            if self._data[right_idx]._skor > self._data[left_idx]._skor:
                large_child_idx = right_idx

        if self._data[large_child_idx]._skor > self._data[j]._skor:
            self.swap(j, large_child_idx)
            self._downheap(large_child_idx)

  def add(self, skor, id, nama, urgensi, kepentingan, keuntungan_jangka_panjang, 
          opportunity_cost, estimasi_biaya, kemampuan_finansial, kategori):
    self._data.append(self.item(skor, id, nama, urgensi, kepentingan, keuntungan_jangka_panjang, opportunity_cost, estimasi_biaya, kemampuan_finansial, kategori))
    self._upheap(len(self._data) - 1)

  def max(self):
    if self.is_empty():
        raise Exception("Belum ada data yang terisi.")
    item = self._data[0]
    return {
        'prioritas': item._skor,
        'id': item._id,
        'nama': item._nama,
        'urgensi': item._Urgensi,
        'kepentingan': item._total_aspirasi,
        'estimasi_biaya': item._estimasi_biaya,
        'keuntungan_jangka_panjang': item._keuntungan_jangka_panjang,
        'opportunity_cost': item._opportunity_cost,
        'kategori': item._kategori
    }

  def remove_max(self):
    if self.is_empty():
        raise Exception("Belum ada data yang terisi.")
    self.swap(0, len(self._data) - 1)
    item = self._data.pop()
    if not self.is_empty():
      self._downheap(0)
    return {
        'prioritas': item._skor,
        'id': item._id,
        'nama': item._nama,
        'urgensi': item._Urgensi,
        'kepentingan': item._total_aspirasi,
        'estimasi_biaya': item._estimasi_biaya,
        'keuntungan_jangka_panjang': item._keuntungan_jangka_panjang,
        'opportunity_cost': item._opportunity_cost,
        'kategori': item._kategori
    }

  def has_left(self, j):
    return self.left_child(j) < len(self._data)

  def has_right(self, j):
    return self.right_child(j) < len(self._data)

  def is_empty(self):
    return len(self._data) == 0

  def hitung_kategori(self, skor):
      if skor >= 4.5:
        return "Sangat Penting"
      elif (skor >= 3.5):
        return "Penting"
      elif (skor >= 2.5):
        return "Cukup Penting"
      elif (skor >= 1.5):
        return "Kurang Penting"
      else:
        return "Tidak Penting"

  def hitung_kemampuan_finansial(self, estimasi_biaya, dana_tersedia):
    if estimasi_biaya < dana_tersedia * 0.2:
      kemampuan_finansial = 5
    elif (estimasi_biaya < dana_tersedia * 0.4):
      kemampuan_finansial = 4
    elif (estimasi_biaya < dana_tersedia * 0.6):
      kemampuan_finansial = 3
    elif (estimasi_biaya < dana_tersedia * 0.8):
      kemampuan_finansial = 2
    else:
      kemampuan_finansial = 1
    return kemampuan_finansial 
  
  def skor_prioritas(self,urgensi, kepentingan, keuntungan_jangka_panjang, opportunity_cost, kemampuan_finansial):
    skor = ((urgensi * 0.4) + (kepentingan * 0.3) + (keuntungan_jangka_panjang * 0.1) + (opportunity_cost * 0.1) + (kemampuan_finansial * 0.1))
    return skor

  def tampil(self):
    if self.is_empty():
      print("Belum ada data yang terisi")
      return
    
    temp = HeapPriorityQueu()
    for i in range(len(self._data)):
      item = self._data[i]
      temp._data.append(self.item(item._skor, item._id, item._nama, item._Urgensi, item._total_aspirasi, item._keuntungan_jangka_panjang, item._opportunity_cost, item._estimasi_biaya, item._kemampuan_finansial, item._kategori))

    while not temp.is_empty():
      item = temp.remove_max()
      print(f"\nID                      : {item['id']}")
      print(f"Nama                      : {item['nama']}")
      print(f"Prioritas                 : {item['prioritas']:.2f}")
      print(f"Urgensi                   : {item['urgensi']}")
      print(f"Kepentingan               : {item['kepentingan']}")
      print(f"Estimasi                  : Rp {item['keuntungan_jangka_panjang']}")
      print(f"Keuntungan Jangka Panjang : {item['opportunity_cost']}")
      print(f"Opportunity Cost          : {item['estimasi_biaya']}")
      print(f"Kategori                  : {item['kategori']}")

hpq = HeapPriorityQueu()

total_dana = 1000000000
id = 1

while True:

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
        urgensi  = float(input("Urgensi (1-5): "))
        kepentingan = int(input("Kepentingan (1-5): "))
        keuntungan_jangka_panjang = int(input("Keuntungan Jangka Panjang (1-5): "))
        opportunity_cost = int(input("Opportunity Cost (1-5): "))
        estimasi_biaya = float(input("Estimasi Biaya: Rp "))
        kemampuan_finansial = hpq.hitung_kemampuan_finansial(estimasi_biaya, total_dana)
        prioritas = hpq.skor_prioritas(urgensi, kepentingan, keuntungan_jangka_panjang, opportunity_cost, kemampuan_finansial)
        kategori = hpq.hitung_kategori(prioritas)
        hpq.add(prioritas, id, nama, urgensi, kepentingan, keuntungan_jangka_panjang, opportunity_cost, estimasi_biaya, kemampuan_finansial, kategori)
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
            print (f"Dana yang tersedia: Rp {total_dana}")
            print (f"\n=== Prioritas Tertinggi ===")
            print(f"\nID                      : {data_max['id']}")
            print(f"Nama                      : {data_max['nama']}")
            print(f"Prioritas                 : {data_max['prioritas']:.2f}")
            print(f"Urgensi                   : {data_max['urgensi']}")
            print(f"Kepentingan               : {data_max['kepentingan']}")
            print(f"Estimasi                  : Rp {data_max['estimasi_biaya']}")
            print(f"Keuntungan Jangka Panjang : {data_max['keuntungan_jangka_panjang']}")
            print(f"Opportunity Cost          : {data_max['opportunity_cost']}")
            print(f"Kategori                  : {data_max['kategori']}")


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
                item = hpq._data[index_edit]
                print(f"\nData ID                     : {item._id}")
                print(f"Prioritas                     : {item._skor:.2f}")
                print(f"1. Urgensi                    : {item._Urgensi}")
                print(f"2. Kepentingan                : {item._total_aspirasi}")
                print(f"3. Estimasi Biaya             : Rp {item._estimasi_biaya}")
                print(f"4. Keuntungan Jangka Panjang  : {item._keuntungan_jangka_panjang}")
                print(f"5. Opportunity Cost           : {item._opportunity_cost}")
                print(f"6. Dana Tersedia              : Rp {total_dana}")

                pilihan_edit = input("\nPilih data yang ingin diupdate (1-6): ")

                if (pilihan_edit == "1"):
                    new_urgensi = float(input("Masukkan urgensi baru (1-5): "))
                    hpq._data[index_edit]._Urgensi = new_urgensi
                elif (pilihan_edit == "2"):
                    new_kepentingan = int(input("Masukkan kepentingan baru (1-5): "))
                    hpq._data[index_edit]._total_aspirasi = new_kepentingan
                elif (pilihan_edit == "3"):
                    new_estimasi = float(input("Masukkan estimasi biaya baru: Rp "))
                    hpq._data[index_edit]._estimasi_biaya = new_estimasi
                elif (pilihan_edit == "4"):
                    new_keuntungan = float(input("Masukkan keuntungan jangka panjang baru (1-5): "))
                    hpq._data[index_edit]._keuntungan_jangka_panjang = new_keuntungan
                elif (pilihan_edit == "5"):
                    new_opportunity = float(input("Masukkan opportunity cost baru (1-5): "))
                    hpq._data[index_edit]._opportunity_cost = new_opportunity
                elif (pilihan_edit == "6"):
                    new_dana = float(input("Masukkan dana tersedia baru: Rp "))
                    total_dana = new_dana
                else:
                  print("\nPilihan tidak valid.")
                  continue

                item._kemampuan_finansial = hpq.hitung_kemampuan_finansial(item._estimasi_biaya, total_dana)
                item._skor = hpq.skor_prioritas(item._Urgensi, item._total_aspirasi, item._keuntungan_jangka_panjang, item._opportunity_cost, item._kemampuan_finansial)
                item._kategori = hpq.hitung_kategori(item._skor)

                hpq._upheap(index_edit)
                hpq._downheap(index_edit)
              else:
                print("\nID project tidak ditemukan.")
          except ValueError:
            print("\nInput tidak valid!!")

      case "4":
        if hpq.is_empty():
          print("\nBelum ada data yang terisi.")
          continue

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
        break
        exit()
      case _:
        print("\nPilihan tidak valid. Silakan coba lagi.")