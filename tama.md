1. (MVP - Minimum Viable Product): Bara en while-loop, health, hunger och feed. Dör den om den blir för hungrig?

2. Lägg till din actions-lista, happiness och inmatning från spelaren (input).

3. ASCII-art som ändras! Om happiness > 70 skrivs en glad gubbe ut ^_^. Om health < 30 skrivs en sjuk gubbe ut x_x.

---

I orginalet så fanns det funktioner för:

1. Åldrande
  En riktig Tamagotchi utvecklas från ägg till bebis, tonåring och vuxen. Vilken typ av vuxen den blir beror på hur väl man tagit hand om den.
  Lägg till en variabel ålder = 0. Öka den med 1 varje varv.
  Använd en if/elif-struktur för utskriften.
  Exempel: Om åldern är över 20 och missade_matningar > 3, då blir den klen och ledsen. Men vad har det för effekter?

2. Snacks och mat 
  I originalspelet fanns det alltid två matalternativ: "Meal" och "Snack".
  Meal: Sänkte hunger, ökade vikten.
  Snack: Ökade glädjen massor, sänkte inte hunger, men ökade vikten.
  När djuret äter blir det mess?
  
  Mekaniken: Lägg till en variabel för vikt. Om vikten går över t.ex. 20, blir djuret sjukt och tappar hälsa varje runda tills man lekt med det (som bränner vikt).

3. "Falsklarm" och disciplin
  Anledningen till att det fanns en knapp för "Discipline"! Ibland pep Tamagotchin och vägrade äta fast den var hungrig, eller pep på uppmärksamhet fast alla mätare var fulla.

  Hur kodar du det?
  Varje runda körs en slumpgenerator, vilket bestämmer om djuret blir spattigt.
  Om djuret är busig och spelaren väljer "feed", händer inget (djuret vägrar äta).
  
  Spelaren måste välja "discipline" för att få ordning på det lilla monstret.

4. Sjukdom och Medicin
  När det blev för mycket bajs på skärmen (mess) eller djuret vägde mycket(tveksamt) för mycket dök det upp en dödskalle. Då hjälpte varken mat eller lek.

  Hur kodar du det?
  Använd en boolean för sjuk.
  Om mess > 3, så blir djuret sjukt.
  När djuret är sjukt sjunker health dubbelt så snabbt, och man kan varken leka eller mata.
  Hur botar du djuret? 10 liter medusin!

5. Minispel
  När man valde "Play" på en Tamagotchi fick man inte bara upp glädjen automatiskt. Man var tvungen att spela ett gissningsspel (ofta gissa om nästa siffra är högre eller lägre) och vinna för att glädjen skulle öka.

  Rätt gissning ger +10 happiness. Fel gissning ger ingenting.
  