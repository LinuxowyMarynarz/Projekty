#Importy
import tkinter as tk
from tkinter import messagebox
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCIEZKA = os.path.join(BASE_DIR, "obraz.png")

#Konfiguracja
root = tk.Tk()
root.geometry("650x600")
root.title("Proste Tkinter")
root.configure(bg="black")

#Funkcje
def Akcja():
    messagebox.showinfo("Info!", "Czekolada")

#Main
napis = tk.Label(root, text="Gofry Z Nutellą", bg="black", fg="white")
napis.pack(pady=30)

click = tk.Button(root, text="Naciśnij!", command=Akcja)
click.pack(pady=10)

#Obraz
foto = tk.PhotoImage(file=SCIEZKA)

obraz = tk.Label(root, image=foto, bg="black")
obraz.image = foto
obraz.pack(pady=20)

root.mainloop()
