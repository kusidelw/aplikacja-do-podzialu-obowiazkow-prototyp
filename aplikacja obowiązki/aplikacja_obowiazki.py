import tkinter as tk
from tkinter import ttk
from tkcalendar import Calendar  
from tkinter import messagebox
import pandas as pd
import random
import os
#============================================================================

imiona = pd.read_csv('imiona.csv',header=None, encoding= 'utf-8', sep=';') 
imie = imiona.values.tolist()



#============================================================================

#obowiazek = pd.read_csv("obowiazki.csv", header=None, sep=';')
#obowiazek.columns = (["Zadanie","Ilosc"])     
#bowiazek.to_csv("obowiazki.csv", index=False, sep=';')  

'''
Zadaniem programu jest przydzielanie obowiązków pomiedzy dwie osoby. Zadanie można dodać za pomocą textboxów. Dodawany jest tam 
typ obowiązków oraz ilość razy w tygodniu. Po dodaniu wszytkich obowiązków, następuje losowanie między dwie osby w sposób losowy.
Istnieją zabezpieczenia, jak komunikat o tym, że pola dodania nie mogą być puste lub komunikat o zakończeniu dodawania obowiązków do 
wykonania. 


'''


def wczytywanie():
    if not os.path.isfile("obowiazki.csv") or os.path.getsize("obowiazki.csv") == 0:
        obowiazek = pd.DataFrame(columns=["Zadanie", "Ilosc"])
        obowiazek.to_csv("obowiazki.csv", index=False, sep=';')
    if os.path.exists("osoba1.csv") and os.path.getsize("osoba1.csv") > 0:
        csvosoba1 = pd.read_csv("osoba1.csv", header=None, sep=';')
    else:
        csvosoba1 = pd.DataFrame()
    if os.path.exists("osoba2.csv") and os.path.getsize("osoba2.csv") > 0:
        csvosoba2 = pd.read_csv("osoba2.csv", header=None, sep=';')
    else:
        csvosoba2 = pd.DataFrame()

wczytywanie()

zadania= []
flaga = 1
def dodawanie_do_listy_zadan():
    global flaga
    zadaniedodaj = zadanie.get()
    ilosc = iloscwTygodniu.get()
    csvosoba1 = pd.DataFrame()
    csvosoba1.to_csv("osoba1.csv", mode="w", index=False, header=False, sep=';')
    csvosoba2 = pd.DataFrame()
    csvosoba2.to_csv("osoba2.csv", mode="w", index=False, header=False, sep=';')

    if zadaniedodaj.strip()!="" and ilosc.strip() != "":
        flaga = 1
        
        obowiazek = pd.DataFrame({
            "Zadanie": [zadaniedodaj],
            "Ilosc": [f'{ilosc}']})
        obowiazek.to_csv("obowiazki.csv", mode="a", index=False, header=False, sep=';')
        z= pd.read_csv('obowiazki.csv',encoding= 'utf-8', sep=';')
        
        listaZadan.delete(0, tk.END)
        for _, row in z.iterrows():
            listaZadan.insert(tk.END, f"{row['Zadanie']} - {row['Ilosc']}")

    else: 
        tk.messagebox.showinfo(title= "błąd!", message = "błąd dodania")
    zadanie.delete(0, tk.END)
    iloscwTygodniu.delete(0, tk.END)



def losowanie():
    z = pd.read_csv('obowiazki.csv',encoding= 'utf-8', sep=';', header=0)
    zadania = z.values.tolist()
    global flaga
    osoba1.delete(0, tk.END)
    osoba2.delete(0, tk.END)
    if flaga != 1:
        random.shuffle(zadania)
        polowa = len(zadania)//2
        los = random.randint(1,2)
        print(los)
        if len(zadania)%2==0:
            zadaniaos1 = zadania[:polowa]
            csvosoba1 = pd.DataFrame(zadaniaos1)
            csvosoba1.to_csv("osoba1.csv", mode="a", index=False, header=False, sep=';')
            zadaniaos2 = zadania[polowa:]
            csvosoba2 = pd.DataFrame(zadaniaos2)
            csvosoba2.to_csv("osoba2.csv", mode="a", index=False, header=False, sep=';')
    
        else:
            if los==1:
                zadaniaos1 = zadania[:polowa]
                zadaniaos2= zadania[polowa:]
                csvosoba1 = pd.DataFrame(zadaniaos1)
                csvosoba1.to_csv("osoba1.csv", mode="a", index=False, header=False, sep=';')
                csvosoba2 = pd.DataFrame(zadaniaos2)
                csvosoba2.to_csv("osoba2.csv", mode="a", index=False, header=False, sep=';')
    
            else: 
                zadaniaos1 = zadania[:polowa+1]
                zadaniaos2= zadania[polowa+1:]
                csvosoba1 = pd.DataFrame(zadaniaos1)
                csvosoba1.to_csv("osoba1.csv", mode="a", index=False, header=False, sep=';')
                csvosoba2 = pd.DataFrame(zadaniaos2)
                csvosoba2.to_csv("osoba2.csv", mode="a", index=False, header=False, sep=';')
    

        for zad in zadaniaos1:
            osoba1.insert(tk.END, f"{zad[0]} - {zad[1]}")
        for zad in zadaniaos2:
            osoba2.insert(tk.END, f"{zad[0]} - {zad[1]}")

        czyszczniecsv = pd.DataFrame(columns=["Zadanie", "Ilosc"])
        czyszczniecsv.to_csv('obowiazki.csv', index=False, sep=';')

        zadania.clear()
        flaga=1
    else:
        flaga=0
        tk.messagebox.showinfo(title= "ostrzeżenie!", message = "po losowaniu nie bedzie mozliwe dodanie wiecej rzeczy do aktualnej listy zadań")



        
    
#============================================================================

#============================================================================


okno = tk.Tk()
okno.title("Aplikacja do obiązku")
okno.geometry("750x420")
okno.configure(bg="white")

osoba1 = tk.Listbox(okno, height=20, width=30)
osoba1.grid(row=0, column=0, padx=10, pady=10)

osoba2 = tk.Listbox(okno, height=20, width=30)
osoba2.grid(row=0, column=1, padx=10, pady=10)

if os.path.exists("osoba1.csv") and os.path.getsize("osoba1.csv") > 0:
    pierwszywczyt = pd.read_csv("osoba1.csv", sep=';', header=None, names=["Zadanie", "Ilosc"])
    for _, row in pierwszywczyt.iterrows():
        osoba1.insert(tk.END,f"{row['Zadanie']} - {row['Ilosc']}")
if os.path.exists("osoba2.csv") and os.path.getsize("osoba2.csv") > 0:
    drugiwczyt = pd.read_csv("osoba2.csv", sep=';', header=None, names=["Zadanie", "Ilosc"])
    for _, row in drugiwczyt.iterrows():
        osoba2.insert(tk.END,f"{row['Zadanie']} - {row['Ilosc']}")

imie1 = tk.Label(okno, text= imie[0][0])
imie1.grid(row=1,column=0, padx=10, pady=10)

imie2 = tk.Label(okno, text= imie[0][1])
imie2.grid(row=1,column=1, padx=10, pady=10)

losuj = tk.Button(okno, text="losuj", width=15, command= losowanie)
losuj.grid(row=1, column=0, columnspan=2, pady=10)

#kalendarz = Calendar(okno, selectmode='day', year=2025, month=6, day=1)
#kalendarz.grid(row=0, column=2, padx=10, pady=10)

zadanie = tk.Entry(okno, width=40)
zadanie.grid(row=0, column=2, padx=10, pady=(10, 5), sticky="n")

iloscwTygodniu = tk.Entry(okno, width=40)
iloscwTygodniu.grid(row=0, column=2, padx=10, pady=(50, 5), sticky="n")

dodaj = tk.Button(okno, text="dodaj zadanie", width=10,command= dodawanie_do_listy_zadan)
dodaj.grid(row=0, column=2, padx=10, pady=(90, 5), sticky="n")

listaZadan = tk.Listbox(okno, height=10, width=50)
listaZadan.grid(row=0, column=2, padx=10, pady=(150, 5), sticky="n")
#============================================================================



okno.mainloop()
