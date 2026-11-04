# Valters Šaroks 11.a
# Spēles mērķis: Godīgi sakot nav ne jausmas, bet minu, ka spēles izveides mērķis ir iemācīties mainīgo tipus un operātorus.

vards = input("Ievadi varoņa vārdu: ")
speks = 0
veiksme = 0.0

while True:
    speks = input("Uzbrukuma spēks: ")
    try: speks = int(speks)
    except ValueError: print("Ievadi tikai int skaitli!")
    if isinstance(speks, int): break

while True:
    veiksme = input("Veiksmes koeficients: ")
    try: veiksme = float(veiksme)
    except ValueError: print("Ievadi tikai float skaitli!")
    if isinstance(veiksme, float): break

vards_2 = input("Ievadi otrā varoņa vārdu: ")
speks_2 = 0
veiksme_2 = 0.0

while True:
    speks_2 = input("Uzbrukuma spēks: ")
    try: speks_2 = int(speks_2)
    except ValueError: print("Ievadi tikai int skaitli!")
    if isinstance(speks_2, int): break

while True:
    veiksme_2 = input("Veiksmes koeficients: ")
    try: veiksme_2 = float(veiksme_2)
    except ValueError: print("Ievadi tikai float skaitli!")
    if isinstance(veiksme_2, float): break

rezultats = (speks ** 2) * veiksme
rezultats_2 = (speks_2 ** 2) * veiksme_2
print(f"{vards} duelī iegūst {rezultats:.1f} punktus!")
print(f"{vards_2} duelī iegūst {rezultats_2:.1f} punktus!")
