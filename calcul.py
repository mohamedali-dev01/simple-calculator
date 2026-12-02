import tkinter as tk
from tkinter import messagebox

fenetre = tk.Tk()
fenetre.title("Ma calculatrice")
fenetre.geometry("380x300")
fenetre.configure(bg="lightblue")

tk.Label(fenetre, text="CALCULATRICE").grid(
    row=0, column=0, columnspan=2, pady=8)

tk.Label(fenetre, text="Premier nombre :").grid(
    row=1, column=0, padx=5, pady=4, sticky="e")
champ1 = tk.Entry(fenetre)
champ1.grid(row=1, column=1, padx=5, pady=4)

tk.Label(fenetre, text="Deuxième nombre :").grid(
    row=2, column=0, padx=5, pady=4, sticky="e")
champ2 = tk.Entry(fenetre)
champ2.grid(row=2, column=1, padx=5, pady=4)

resultat = tk.Label(fenetre, text="Résultat :")
resultat.grid(row=3, column=0, columnspan=2, pady=8)

tk.Label(fenetre, text="Choisissez une opération").grid(
    row=4, column=0, columnspan=2)


def additionner():
    try:
        a = float(champ1.get())
        b = float(champ2.get())
        somme = a + b
        resultat.config(text="Résultat : " + str(somme))
    except ValueError:
        messagebox.showerror("Erreur", "Saisissez deux nombres valides.")


def soustraire():
    try:
        a = float(champ1.get())
        b = float(champ2.get())
        difference = a - b
        resultat.config(text="Résultat : " + str(difference))
    except ValueError:
        messagebox.showerror("Erreur", "Saisissez deux nombres valides.")


def multiplier():
    try:
        a = float(champ1.get())
        b = float(champ2.get())
        produit = a * b
        resultat.config(text="Résultat : " + str(produit))
    except ValueError:
        messagebox.showerror("Erreur", "Saisissez deux nombres valides.")


def diviser():
    try:
        a = float(champ1.get())
        b = float(champ2.get())
        if b != 0:
            quotient = a / b
            resultat.config(text="Résultat : " + str(quotient))
        else:
            messagebox.showerror("Erreur", "Division par zéro impossible.")
    except ValueError:
        messagebox.showerror("Erreur", "Saisissez deux nombres valides.")


def effacer():
    champ1.delete(0, tk.END)
    champ2.delete(0, tk.END)
    resultat.config(text="Résultat :")


tk.Button(fenetre, text="Addition +",
    command=additionner).grid(row=5, column=0, padx=4, pady=6)

tk.Button(fenetre, text="Soustraction −",
    command=soustraire).grid(row=5, column=1, padx=4, pady=6)

tk.Button(fenetre, text="Multiplication ×",
    command=multiplier).grid(row=6, column=0, padx=4, pady=6)

tk.Button(fenetre, text="Division ÷",
    command=diviser).grid(row=6, column=1, padx=4, pady=6)

tk.Button(fenetre, text="Quitter",
    command=fenetre.destroy).grid(row=7, column=0, columnspan=2, pady=6)

tk.Button(fenetre, text="Effacer",
    command=effacer).grid(row=8, column=0, columnspan=2, pady=6)

fenetre.mainloop()
