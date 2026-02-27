import tkinter as tk #mengimport module tkinter
from tkinter import ttk #import ttk() widget
from tkinter.messagebox import showinfo

#init
window = tk.Tk.() #mwmbuat object window berisi window Tk()
window.configure(bg="white")#mengubah background window menjadi putih
window.geometry ("300x200") #mengubah size window dalam satuan pixel
window.resizable(False,False) #window x,y tidak bisa diresize
window.title("sapa") #mengubah title window

#Variable
NAMA_DEPAN = tk.StringVar #membuat constant
NAMA_BELAKANG = tk.StringVar #membuat constant

#Fungsi 
def tombol_click():
    pesan="hello {NAMA_DEPAN.get()} {NAMA_BELAKANG.get()}, Have a nice day"
    showinfo(title="Hi" ,message=pesan)

#frame input
input_frame = ttk.Frame(window) #menggunakan widget ttk untuk memakai frame yang akan berisi window
input_frame.pack(padx=10, fill="x", expand=True) #membuat layout dengan pack

#komponen
#1. label nama depan
nama_depan_label = ttk.(input_frame, text="Nama Depan:") #label text Aisha pada frame input
nama_depan_label.pack(padx=10, fill="x", expand=True) #membuat pack layout untuk label
#2. entry nama depan
nama_depan_label = ttk.Label(input_frame,textvariable=NAMA_BELAKANG) #entry akan masuk ke constant NAMA_DEPAN
nama_depan_label.pack(padx=10, fill="x", expand=True)
#3. Label nama belakang
nama_belakang_entry = ttk.Entry(input_frame,textvariable="Nama Belakang:") #label text Aisha pada frame input
nama_belakang_entry.pack(padx=10, fill="x", expand=True) #membuar pack layput untuk label
#4. entry nama belakang
nama_belakang_entry = ttk.Entry(input_frame, textvariable=NAMA_BELAKANG) #entry akan masuk ke constant NAMA_DEPAN
nama_belakang_entry.pack(padx=10, fill="x",expand=True)
#5. tombol
tombol = ttk.Button(input_frame,text="Sapa!", command=tombol_click)
tombol.pack(fil='x', expand=True,pady=10)

window.mainloop() #metode mainloop menjalankan program hingga apk close