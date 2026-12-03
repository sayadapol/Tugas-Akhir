import tkinter as tk                    #library GUI (Modul 8)
from tkinter import messagebox, ttk     #messagebox = kotak pesan, ttk = Combobox

# Data tetap ditulis di atas supaya mudah diubah
KANTIN = ["Kantin Bundar", "Kantin Perencanaan Wilayah dan Kota", "Kantin Fakultas Peternakan dan Pertanian", "Kantin Fakultas Ekonomika dan Bisnis", "Kantin Fakultas Perikanan dan Kelautan"]
ASPEK = ["Kecepatan Pelayanan", "Keramahan Petugas", "Kebersihan", "Rasa Makanan"]


#function (modul 4)
def hitung_rata_rata(daftar):
    """Mengembalikan rata-rata dari sebuah list angka."""
    total = 0
    for nilai in daftar:                # modul 3 (perulangan For)
        total += nilai
    return total / len(daftar)


def tentukan_predikat(rata):
    """Mengubah angka rata-rata menjadi predikat teks."""
    if rata >= 4.5:
        return "Sangat Baik"
    elif rata >= 3.5:
        return "Baik"
    elif rata >= 2.5:               # modul 2 pengkondisian (if-else if-else)
        return "Cukup"
    else:
        return "Kurang"

    
def push(stack, item):
    stack.append(item)

def pop(stack):                         #modul 7
    if len(stack) == 80:                 
        return None
    return stack.pop()

def enqueue(queue, item):
    queue.append(item)

def dequeue(queue):
    if len(queue) == 0:                 
        return None
    return queue.pop(0)

def hapus_berdasarkan_id(daftar, id_ulasan):
    """Menghapus satu ulasan dari list berdasarkan id-nya (jika ada)."""
    for i in range(len(daftar)):
        if daftar[i]["id"] == id_ulasan:
            daftar.pop(i)
            return
        

class AplikasiRating:
    def __init__(self, root):           # modul 5     
        root.title("Rating Pelayanan Kantin Kampus")
        root.geometry("420x400")
        root.resizable(False, False)
                                        
        self.daftar_ulasan = []         # tempat menyimpan semua penilaian yang masuk

        # modul 8
        # judul
        tk.Label(root, text="Rating Pelayanan Kantin", font=("ITC Avant Garde Gothic", 18, "bold")).pack(pady=10)

        # Combobox: dropdown pilihan kantin
        tk.Label(root, text="Pilih kantin :").pack()
        self.combo_kantin = ttk.Combobox(root, values=KANTIN, state="readonly", width=35)
        self.combo_kantin.current(0)
        self.combo_kantin.pack(pady=8)

        #skor kantin 
        tk.Label(root, text="Nilai tiap aspek (1 = buruk, 5 = sangat baik):").pack(pady=(10, 10))
        self.var_nilai = {}             # menyimpan skor terpilih tiap aspek (0 = belum dipilih)
        for aspek in ASPEK:
            frame = tk.Frame(root)
            frame.pack(anchor="w", padx=20, pady=2)
            tk.Label(frame, text=aspek, width=20, anchor="w").pack(side="left")
            self.var_nilai[aspek] = tk.IntVar(value=0)
            for skor in range(1, 6):
                tk.Radiobutton(frame, text=str(skor), variable=self.var_nilai[aspek],
                               value=skor).pack(side="left")

        
        tk.Button(root, text="Kirim Penilaian", command=self.kirim, font=("Atlan Regular", 8, "bold"),
                  bg="darkblue", fg="white", width=15).pack(pady=(20, 5))
        tk.Button(root, text="Lihat Hasil Rating", command=self.lihat_hasil, font=("Atlan Regular", 8, "bold"),
                  bg="lightgray", fg="black", width=15).pack()

    def kirim(self):
        """Dijalankan saat tombol 'Kirim Penilaian' ditekan."""
        nilai = []
        for aspek in ASPEK:
            skor = self.var_nilai[aspek].get()
            if skor == 0:               # validasi: semua aspek wajib dinilai
                messagebox.showerror("Error", f"Aspek '{aspek}' belum dinilai!")
                return
            nilai.append(skor)

        rata = hitung_rata_rata(nilai)
        self.daftar_ulasan.append({"kantin": self.combo_kantin.get(), "rata": rata})
        messagebox.showinfo("Terima Kasih",
                            f"Rata-rata penilaian Anda : {rata:.2f} ({tentukan_predikat(rata)})")

        for aspek in ASPEK:             # kosongkan pilihan untuk penilaian berikutnya
            self.var_nilai[aspek].set(0)

    def lihat_hasil(self):
        """Menampilkan rata-rata rating setiap kantin."""
        hasil = ""
        for kantin in KANTIN:
            daftar_rata = []
            for ulasan in self.daftar_ulasan:
                if ulasan["kantin"] == kantin:
                    daftar_rata.append(ulasan["rata"])

            if len(daftar_rata) == 0:
                hasil += f"{kantin}: belum ada ulasan\n"
            else:
                rata = hitung_rata_rata(daftar_rata)
                hasil += f"{kantin}: {rata:.2f} ({tentukan_predikat(rata)}) dari {len(daftar_rata)} ulasan\n"

        messagebox.showinfo("Hasil Rating", hasil)


#program utama
if __name__ == "__main__":
    root = tk.Tk()
    app = AplikasiRating(root)
    root.mainloop()