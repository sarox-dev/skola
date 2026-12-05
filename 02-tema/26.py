"""Skaitļu duelītis diviem varoņiem.

Autors: Valters Šaroks, 11.a klase
Pēdējo labojumu datums: 2026-12-05
Mērķis: aprēķināt un salīdzināt divu varoņu iegūtos punktus.

P.S sākotnējā versijā izlaidu pilnībā visus testus, jo jau zināju
kā viss strādā, tāpēc commit vēsture ir tik tukša. :(
"""

vards = input("Ievadi pirmā varoņa vārdu: ")

# Visur pievienoju papildus pārbaudes, lai nerastos kļūda pie nepareizas
# ievades, bet prasītu atkal konkrēto ievadi ierakstīt.
while True:
    try:
        speks = int(input("Pirmā varoņa uzbrukuma spēks (vesels skaitlis): "))
        break
    except ValueError:
        print("Lūdzu, ievadi veselu skaitli, piemēram, 5.")

while True:
    try:
        veiksme = float(
            input("Pirmā varoņa veiksmes koeficients (piem., 1.2): ")
        )
        break
    except ValueError:
        print("Lūdzu, ievadi skaitli ar punktu, piemēram, 1.2.")

vards_2 = input("Ievadi otrā varoņa vārdu: ")

while True:
    try:
        speks_2 = int(input("Otrā varoņa uzbrukuma spēks (vesels skaitlis): "))
        break
    except ValueError:
        print("Lūdzu, ievadi veselu skaitli, piemēram, 5.")

while True:
    try:
        veiksme_2 = float(
            input("Otrā varoņa veiksmes koeficients (piem., 1.2): ")
        )
        break
    except ValueError:
        print("Lūdzu, ievadi skaitli ar punktu, piemēram, 1.2.")

# Spēka kvadrātu ietekmē veiksme, bet puse spēka dod papildu punktus.
rezultats = (speks ** 2) * veiksme + speks // 2
rezultats_2 = (speks_2 ** 2) * veiksme_2 + speks_2 // 2
starpiba = rezultats - rezultats_2

print(f"{vards} duelī iegūst {rezultats:.1f} punktus!")
print(f"{vards_2} duelī iegūst {rezultats_2:.1f} punktus!")
print(f"{vards} rezultāta starpība pret {vards_2}: {starpiba:.1f} punkti.")
