# Skaitļu duelīša plāns

## Ievade

Katram no diviem varoņiem ievada vārdu, uzbrukuma spēku (veselu skaitli) un veiksmes koeficientu (skaitli, kuram var būt decimāldaļa). Nepareiza skaitļa gadījumā ievadi atkārto.

## Apstrāde

Abiem varoņiem atsevišķi aprēķina punktus pēc vienas formulas:

```text
punkti = (spēks ** 2) * veiksme + spēks // 2
```

Spēka kvadrāts palielina stiprāka varoņa punktus, veiksmes koeficients tos reizina, bet puse spēka, noapaļota uz leju, dod papildu punktus. Formula izmanto četrus dažādus operatorus: `**`, `*`, `+` un `//`. Beigās no pirmā varoņa rezultāta atņem otrā rezultātu.

## Izvade

Programma parāda katra varoņa punktus un pirmā varoņa rezultāta starpību pret otro, visus ar vienu ciparu aiz decimālpunkta. Negatīva starpība nozīmē, ka otrajam varonim ir vairāk punktu.

## Darbības soļi

1. Pajautāt pirmā varoņa vārdu, spēku un veiksmi.
2. Ja spēka vai veiksmes ievadi nevar pārveidot par skaitli, pajautāt to vēlreiz.
3. Tāpat iegūt otrā varoņa datus.
4. Aprēķināt katra varoņa punktus pēc vienas formulas.
5. Atņemt otrā varoņa punktus no pirmā varoņa punktiem.
6. Parādīt abus rezultātus un to starpību.

## Trīs aprēķinu piemēri

| Spēks | Veiksme | Aprēķins | Rezultāts |
| --- | --- | --- | --- |
| 4 | 1.5 | (4^2 * 1.5) + (4 // 2) = 24 + 2 | 26.0 |
| 5 | 1.2 | (5^2 * 1.2) + (5 // 2) = 30 + 2 | 32.0 |
| 3 | 0.5 | (3^2 * 0.5) + (3 // 2) = 4.5 + 1 | 5.5 |
