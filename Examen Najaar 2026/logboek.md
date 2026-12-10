# AI-Logboek – Examen Python (Opdracht 4: Beleggingsportefeuille)
**Naam:** Leonie Colemont  
**Datum:** 27 november 2026  

---

### Prompt 1 (27 november 2026)
**Mijn prompt:**  
*"Examen Python – Opdracht 4: Beleggingsportefeuille [volledige examenopdracht geplakt]. Ik ben er zwaar door geïntimideerd."*

**Antwoord van de AI:**  
De AI stelde me gerust dat alle gevraagde onderdelen binnen hoofdstuk 1 tot en met 5 vallen en stelde een stappenplan voor: eerst de basisonderdelen werkend maken met lussen, daarna opdelen in functies (met parameters, `return` en docstrings), dan één van de twee uitbreidingen kiezen en tijdens het coderen meteen het logboek en de GitHub-commits bijhouden.

---

### Prompt 2 (27 november 2026)
**Mijn prompt:**  
*"1. Ik wou hiermee beginnen maar ik heb niet eens tegoei door wat ze van me willen: Per aandeel de gemiddelde, hoogste en laagste koers tonen."*

**Antwoord van de AI:**  
De AI legde uit hoe de startgegevens zijn opgebouwd (een dictionary met daarin per bedrijf `"aantal"` en een lijst `"koersen"`). Omdat de opdracht verbiedt om `sum()`, `min()` en `max()` te gebruiken voor deze berekening, legde de AI uit hoe we handmatig met een `for`-lus de som optellen en met `if`-statements de hoogste en laagste koers bijhouden.

---

### Prompt 3 (27 november 2026)
**Mijn prompt:**  
*"Oke dus stap een is eerst per aandeel een lijst maken die bijvoorbeeld koersentech heet en daar dat dan inzetten of is dit al fout?"*

**Antwoord van de AI:**  
De AI gaf aan dat aparte variabelen aanmaken wel werkt, maar leidt tot kopiëren en plakken van code (wat niet mag). In plaats daarvan gebruiken we een `for naam in aandelen:`-lus om met één tijdelijke variabele (`koersen = aandelen[naam]["koersen"]`) automatisch elk aandeel één voor één uit te lezen.

---

### Prompt 4 (27 november 2026)
**Mijn prompt:**  
*"Ik snap nog hoe we aan de slag moetn gaan met de variablen, maar ik weet niet hoe ik de laagste en hoogste koers moet vinden."*

**Antwoord van de AI:**  
De AI legde stap voor stap uit wat er in het geheugen van de computer gebeurt per ronde van de `for`-lus: we starten bij `totaal = 0`, `hoogste = koersen[0]` en `laagste = koersen[0]`, en bij elk volgend getal in de lijst tellen we op bij `totaal` en vergelijken we met `if koers > hoogste:` en `if koers < laagste:`. Na de lus delen we `totaal` door `len(koersen)`.

---

### Prompt 5 (27 november 2026)
**Mijn prompt:**  
*"Bruh wtf ik snap er niks meer van we moesten toch gwn het gemiddelde, hoogste en laagste berekenen. Ik zal al eens sturen wat ik heb gemaakt: [mijn eigen code met startgegevens en eerste for-lus]."*

**Antwoord van de AI:**  
De AI legde uit waarom we `min()`, `max()` en `sum()` niet mochten gebruiken (verplichte bouwsteen *Zelf rekenen*) en plakte de handmatige lus-berekening direct onder mijn eigen werkende lus, met juiste inspringing en een `f-string` met `:.2f` voor 2 decimalen.

---

### Prompt 6 (27 november 2026)
**Mijn prompt:**  
*"Oke is het eerste deel van mijn examenopdracht dan al klaar?"*

**Antwoord van de AI:**  
Ja, Basis-punt 1 werkt hiermee inhoudelijk volledig (en vinkt meteen *Zelf rekenen* en *f-strings* af). Wel gaf de AI de tip om dit werkende stuk code later nog netjes in een eigen functie met `return` en een docstring te gieten.

---

### Prompt 7 (27 november 2026)
**Mijn prompt:**  
*"Ik ga de code die ik nu heb nog eens doorsturen, kijk of de commentaren ook goed zijn of dat die beter moeten om alles echt duidelijk te maken voor mezelf: [code voor Basis 1 gestuurd]."*

**Antwoord van de AI:**  
De AI controleerde mijn code en commentaren. Mijn eigen voorbeelden bij "Ronde 1" waren goed, maar ik kreeg drie verbeterpunten:
1. De tijdelijke test-regel `print(naam, koersen)` verwijderen zodat er geen dubbele uitvoer is.
2. Erbij noteren waarom `laagste` op `koersen[0]` start en niet op `0` (anders blijft `0` altijd het kleinst).
3. Kleine opmaak- en spelfouten in de commentaren verbeteren en tussentijds committen op GitHub.

---

### Prompt 8 (27 november 2026)
**Mijn prompt:**  
*"Ja laten we daaraan beginnen [starten met Basis 2: rendement in % berekenen] en geef me de formule om het rendement te berekenen."*

**Antwoord van de AI:**  
De AI gaf de economische formule voor procentueel rendement `((laatste_dag - eerste_dag) / eerste_dag) * 100` en legde uit hoe je de eerste (`koersen[0]`) en laatste koers (`koersen[-1]`) uit de lijst haalt.

---

### Prompt 9 (27 november 2026)
**Mijn prompt:**  
*"Verbeter indien nodig, zet ook juiste commentaar erbij: [mijn opzetje voor rendement met twee for-lussen] en help me ook al opweg met de best en de slechtse aandoelen want het kan toch niet dat ik die zelf in de koersen moet gaan zoeken om dan zo te programmeren."*

**Antwoord van de AI:**  
De AI verbeterde mijn code door de overbodige tweede `for koers in koersen:`-lus weg te halen (omdat je alleen het eerste en laatste getal nodig hebt, niet alle dagen ertussen). Daarna legde de AI uit hoe we het beste en slechtste aandeel bijhouden met extreme startwaarden (`-999999` en `999999`).

---

### Prompt 10 (27 november 2026)
**Mijn prompt:**  
*"[Code voor beste en slechtste aandeel met een aparte for-lus en inspringende prints] meer commentaar voor de duidelijkheid toevoegen aub."*

**Antwoord van de AI:**  
De AI voegde het zoeken naar het beste en slechtste aandeel samen in één enkele `for naam in aandelen:`-lus (zodat de variabele `rendement` per aandeel wordt vergeleken) en zette de laatste twee `print`-regels helemaal links buiten de lus, zodat pas na afloop het eindresultaat getoond wordt in plaats van na elke stap. Daarnaast werd extra commentaar toegevoegd.

### Prompt 11 (27 november 2026)
**Mijn prompt:**  
*"Oke geef me dit vanaf nu onder iedere prompt en antwoord dat je geeft, nu volgende opdracht 3. Ik snap niet eens goed wat dit wil zeggen in mensentaal, laat staan in python. Kan je dat eens eerst even uitleggen zodat ik al weet wat de bedoeling is en wat mijn leerkracht verwacht van vraag 3?"*

**Antwoord van de AI:**  
De AI vertaalde opdracht 3 eerst naar gewone mensentaal met een rekenvoorbeeld op basis van de startgegevens:
1. Eerst bereken je de totale waarde van je portefeuille door voor elk aandeel `aantal * laatste koers` op te tellen bij het `cash`-bedrag (€ 557 + € 420 + € 519 + € 500 = € 1996,00).
2. Pas daarna kun je voor elk aandeel het procentuele aandeel in die totale waarde berekenen via `(waarde_aandeel / totale_waarde) * 100`. Omdat je het totaal eerst moet kennen voordat je kunt delen, heb je hiervoor in Python twee opeenvolgende `for`-lussen nodig.

### Prompt 12 (27 november 2026)
**Mijn prompt:**  
*"Ik ben natuurlijk begonnen met deel 1 van de oefening en ben al hierop gekomen: [mijn opzetje met `for aantal in stuks:` en `totaal_aandelen = stuks * koersen[-1]`]. Dit werkt duidelijk niet, ik heb een probleem met 'stuks' maar kom niet op de oplossing. Je mag de hele code veranderen als dat nodig is om het efficiënter te maken."*

**Antwoord van de AI:**  
De AI legde uit waarom `for aantal in stuks:` niet werkt: `stuks` is één los geheel getal (geen lijst), dus daar kun je geen `for`-lus op uitvoeren. Daarnaast wees de AI erop dat je de waarde van elk aandeel moet **optellen** bij het totaal (`totale_waarde = totale_waarde + waarde_aandeel`, startend vanaf `cash`), anders wordt de variabele elke ronde overschreven. Tot slot gaf de AI de code voor zowel Deel 1 (totale waarde) als Deel 2 (het percentage per aandeel in een tweede opeenvolgende `for`-lus).

**Wat ik zelf heb aangepast / fouten die ik heb opgelost:**  
* Ik had per ongeluk een `for`-lus gezet op een los getal (`stuks`) in plaats van op een lijst, en ik had `koersen` niet opgehaald uit de dictionary (`aandelen[naam]["koersen"][-1]`). Door die tweede lus weg te laten en de waarden netjes op te tellen bij `totale_waarde = cash`, werkte de berekening wel.

### Prompt 13 (27 november 2026)
**Mijn prompt:**  
*"Je mag me de oefening niet direct geven, ik ben nog steeds bezig aan een examenopdracht en we mogen gelukkig werken met AI maar het is niet de bedoeling dat ik de hele code ga kopiëren en plakken, ik wil dat je me gewoon mee op weg helpt en het me altijd eerst kort in mensentaal uitlegt zodat ik zelf ook al eens kan nadenken over een code."*

**Antwoord van de AI:**  
De AI paste zijn aanpak aan: geen kant-en-klare code meer, maar eerst een uitleg in mensentaal en daarna alleen hints zodat ik zelf kan programmeren. Voor Basis 4 (aandelen kopen en verkopen) legde de AI de logica achter het loket uit: vragen om het aandeel, de actie (kopen/verkopen) en het aantal stuks, en vervolgens controleren of er genoeg `cash` is bij aankoop (prijs + transactiekost) of genoeg aandelen bij verkoop (opbrengst - transactiekost).

### Prompt 14 (27 november 2026)
**Mijn prompt:**  
*"Oké, misschien kunnen we eens een functie gebruiken bij deze opdracht omdat dat nodig is, daarmee moet je me wel aan de gang helpen."*

**Antwoord van de AI:**  
De AI legde uit hoe een functie werkt aan de hand van een fabrieksmachine: parameters zijn de invoer (`aandelen`, `cash`, `transactiekost`), binnenin gebeurt de berekening en met `return cash` geeft de functie het aangepaste geldbedrag netjes terug (zoals vereist door de examenregels rond globale variabelen). De AI gaf enkel het lege geraamte van de functie `handel_aandelen` met een docstring, plus hints om `.lower()` te gebruiken en de returnwaarde op te vangen via `cash = handel_aandelen(...)`.

### Prompt 15 (27 november 2026)
**Mijn prompt:**  
*"Oké laat maar mijn hoofd is aan het crashen dit is wat ik heb: [opzetje binnen `def handel_aandelen` met losse `input("Welk aandeel?")`]. Dit werkt niet maar ik vind het heel moeilijk met die functie, dat is iets waar ik het niet gewoon van ben om mee te werken."*

**Antwoord van de AI:**  
De AI raadde aan om de logica voor kopen en verkopen eerst gewoon los uit te werken zonder `def` en `return`, en pas helemaal op het einde een functie rond de werkende code te zetten. Daarnaast wees de AI op twee kleine aandachtspunten in mijn eerste regel: het resultaat van `input()` moet worden opgeslagen in een variabele (zoals `naam = input(...)`), en de inspringing (tabs) moet op één lijn staan. De AI gaf vervolgens een kort stappenplan om eerst enkel het kopen van aandelen uit te werken.

### Prompt 16 (27 november 2026)
**Mijn prompt:**  
*"Hoe kan ik een 'is niet gelijk aan' doen en kan ik in een functie zo 'if dit EN dat' dan?"*

**Antwoord van de AI:**  
De AI legde de bijbehorende vergelijkings- en logische operatoren uit: in Python schrijf je "is niet gelijk aan" als `!=` (of `not in` bij een dictionary/lijst) en "EN" als `and` (bijvoorbeeld `if actie == "kopen" and totaalprijs <= cash:`).

### Prompt 17 (30 november 2026)
**Mijn prompt:**  
*"Dit is waar ik nu zit: [mijn code voor `def verhandel_aandelen` met controle op `actie` via `!=` en `and`, en controle op `gekozen_aandeel` via `not in`]."*

**Antwoord van de AI:**  
De AI gaf positieve feedback op het gebruik van de functieopbouw, docstring, `.lower()`, `!=` met `and` en `not in`, en het gebruik van `return cash` om de functie vroegtijdig af te breken bij foutieve invoer. Daarna gaf de AI de vervolgstappen in mensentaal voor het tweede deel van de functie: het aantal stuks opvragen (en controleren dat dit groter is dan 0), de laatste slotkoers ophalen en via `if`/`else` de berekening voor kopen (inclusief transactiekost optellen) en verkopen (inclusief transactiekost aftrekken) uitwerken, afgesloten met `return cash`.

### Prompt 18 (30 november 2026)
**Mijn prompt:**  
*"Dit is wat ik heb voor puntje 1, verbeter indien nodig: [mijn code voor invoercontrole met `.isdigit()`, `int()` en `aantal_stuks <= 0`]."*

**Antwoord van de AI:**  
De AI gaf aan dat de invoercontrole met `.isdigit()` sterk is omdat deze zowel niet-numerieke invoer als negatieve getallen afvangt zonder dat `int()` een foutmelding geeft. Enkel bij de controle `if aantal_stuks <= 0:` ontbrak nog een `return cash` om de functie bij invoer `0` ook daadwerkelijk te stoppen.

### Prompt 19 (30 november 2026)
**Mijn prompt:**  
*"Oké top ik heb dat gedaan, bedankt voor de tip! Dit is wat ik heb voor situatie A: kopen. Verbeter weer indien nodig, of als ik een voorwaarde vergeten ben: [mijn code voor `if actie == "kopen":` inclusief transactiekost en saldo-controle]."*

**Antwoord van de AI:**  
De AI bevestigde dat de logica, de berekening van `totale_kost` (inclusief `transactiekost`), de controle `totale_kost <= cash` en het bijwerken van zowel `cash` als het aantal aandelen in de dictionary helemaal kloppen (en wees alleen op een kleine spelfout: "slecht" -> "slechts"). Daarna gaf de AI hints voor Situatie B (verkopen): controleren op voldoende aandelenbezit, de transactiekost aftrekken van de verkoopopbrengst en de functie afsluiten met `return cash`.

### Prompt 20 (30 november 2026)
**Mijn prompt:**  
*"Dit is wat ik nu heb maar het werkt niet, zoek de fout en geef me dan de juiste code: [mijn volledige functie `def verhandel_aandelen` voor kopen en verkopen]."*

**Antwoord van de AI:**  
De AI gaf aan dat de functie zelf inhoudelijk en qua syntax volledig klopt (inclusief een mooie extra controle op een negatieve netto-opbrengst bij verkoop). De enige reden dat er niets gebeurde bij het uitvoeren, was dat de functie nog niet werd aangeroepen onderaan het script. Door helemaal links uitgelijnd `cash = verhandel_aandelen(aandelen, cash, transactiekost)` toe te voegen, wordt de functie uitgevoerd en wordt het nieuwe `cash`-saldo netjes bewaard.

### Prompt 21 (30 november 2026)
**Mijn prompt:**  
*"Oké, mijn code werkt op zich wel maar ik wil dat als ik bijvoorbeeld een foute invoer heb, die dan opnieuw vraagt wat ik wil invoeren."*

**Antwoord van de AI:**  
De AI legde uit hoe je per invoervraag een `while True:`-lus combineert met `break` in plaats van de functie vroegtijdig af te breken met `return cash`. Zolang de invoer ongeldig is, geeft het `else:`-blok een foutmelding en herhaalt de lus de vraag; zodra de invoer geldig is, stapt `break` uit de lus naar de volgende stap.

### Prompt 22 (30 november 2026)
**Mijn prompt:**  
*"Dit is dus wat ik nu heb maar nu doet die echt heel dom want zelfs als ik een juiste invoer heb dan zegt die dat die ongeldig is. Zoek de fout voor mij: [code met `while True:` rond de volledige `def verhandel_aandelen` en `return cash` bij foutieve invoer]."*

**Antwoord van de AI:**  
De AI wees erop dat `while True:` helemaal boven de functiedefinitie (`def`) was geplaatst, waardoor de volledige functie oneindig opnieuw werd uitgevoerd—ook na een geslaagde transactie—en dat binnenin nog steeds `return cash` stond bij foutieve invoer. De AI legde uit hoe ik `def` weer links uitlijn en in plaats daarvan drie aparte, kleine `while True:`-lussen met `break` (zonder tussentijdse `return`) rond de drie losse invoercontroles binnen de functie plaats.

### Prompt 23 (30 november 2026)
**Mijn prompt:**  
*"Nu werken geen één van mijn prints nog, kijk waar de fout zit. Enkel input werkt nu maar dat is niet de bedoeling: [volledige code voor Basis 1 tot en met Basis 4 met de `while True`-lussen binnen `def verhandel_aandelen`]."*

**Antwoord van de AI:**  
De AI controleerde de volledige code en bevestigde dat er geen fout in zit: Python voert eerst de berekeningen van Basis 1, 2 en 3 uit en stopt daarna bij de `input()` van Basis 4, waardoor de eerdere prints in het terminalvenster naar boven zijn weggescrolld. Zodra deze onderdelen straks in een hoofdmenu met keuzes worden gezet, verschijnt elke uitvoer apart op het scherm. Daarnaast wees de AI nog op een ontbrekende spatie in de opmaak van het beste/slechtste aandeel bij Basis 2.

## Logboek – 4 december 2026

### Prompt 24 (4 december 2026)
**Mijn prompt:**  
*"Oké, mijn code doet dus niet meer wat die moet doen en het probleem zit bij puntje 4. Op dit moment wordt de rest van mijn code niet meer geprint en het komt omdat ik van heel puntje 4 een functie heb gemaakt in plaats van ieder onderdeel apart. Kan je dit voor me fixen? [volledige code voor Basis 1 t.e.m. 4]."*

**Antwoord van de AI:**  
De AI legde uit dat het probleem niet wordt veroorzaakt door de functie bij punt 4, maar doordat alle vier de onderdelen nog zonder hoofdmenu achter elkaar worden uitgevoerd, waardoor de eerdere prints wegschuiven zodra de `input()` van punt 4 start. Om de code overzichtelijk te maken en te voldoen aan de examenvereisten rond modulariteit, stelde de AI voor om nu ook van Basis 1, 2 en 3 aparte functies (met docstring en parameters) te maken, en deze daarna onderaan aan te sturen via een keuzemenu.

### Prompt 25 (4 december 2026)
**Mijn prompt:**  
*"Oké top verbeter, na heel veel moeite is het me gelukt dus als er nu iets mis is ga ik u aanvallen."*

**Antwoord van de AI:**  
De AI gaf aan dat de code nog niet was meegeplakt in het bericht en vroeg om de bijgewerkte versie met de drie nieuwe functies door te sturen om deze te controleren.

### Prompt 26 (4 december 2026)
**Mijn prompt:**  
*"Verbeter: [volledige uitgewerkte code met de 4 functies `toon_statistieken`, `toon_rendement`, `toon_portefeuille_waarde`, `verhandel_aandelen` en het `while True`-hoofdmenu]."*

**Antwoord van de AI:**  
De AI controleerde het volledige programma en bevestigde dat alle vier de basisonderdelen en het hoofdmenu foutloos werken en voldoen aan alle examenvereisten (modulaire functies met docstrings, geen `sum()`/`min()`/`max()`, `return cash` in plaats van globale variabelen, en `while True`-invoercontroles). Als kleine afwerkingstip stelde de AI voor om bij optie 3 ook het cashsaldo (en het percentage cash) expliciet mee te printen in de verdeling, zodat het totaal zichtbaar optelt tot 100%.

### Prompt 27 (4 december 2026)
**Mijn prompt:**  
*"Oké, bedankt voor de mooie en terechte commentaar. Ik zal mijn code van nu weer doorsturen, verbeter weer indien nodig: [volledige bijgewerkte code inclusief cashpercentage bij optie 3 en buitenste `while True`-lus met `'stop'`-optie in `verhandel_aandelen`]."*

**Antwoord van de AI:**  
De AI controleerde de vernieuwde versie en bevestigde dat deze volledig foutloos en examenwaardig is. Met name de combinatie van een buitenste `while True`-lus (om direct opnieuw te proberen bij onvoldoende cash of aandelen) en de `'stop'`-optie (zodat de gebruiker nooit vast komt te zitten) werkt uitstekend, en de toevoeging van het cashpercentage maakt de verdeling in optie 3 compleet.

### Prompt 28 (4 december 2026)
**Mijn prompt:**  
*"Ik wil nu oefening 5 maken."*

**Antwoord van de AI:**  
De AI vroeg om eerst de exacte opgavetekst van oefening 5 uit de examenopdracht te delen, zodat deze vervolgens eerst in mensentaal en daarna met gerichte hints uitgewerkt kan worden.

### Prompt 29 (4 december 2026)
**Mijn prompt:**  
*"Beide alsjeblieft dan kan ik al eens beginnen na te denken op de goede weg omdat ik niet meer zoveel tijd heb en ik liefst wel al klaar wil zijn."*

**Antwoord van de AI:**  
De AI gaf aan direct klaar te staan om zowel de uitleg in mensentaal als de concrete programmeerhints te geven, zodra de exacte opgavetekst van oefening 5 uit het opdrachtblad is gedeeld.

### Prompt 30 (4 december 2026)
**Mijn prompt:**  
*"Basis (verplicht): 1 t/m 5 [waaronder 5. Een nieuwe dag toevoegen: voor elk aandeel een nieuwe slotkoers ingeven] + Uitbreiding (kies er één): volatiliteit per aandeel berekenen met math.sqrt OF met random 30 extra dagen simuleren (-3% tot +3%) en portefeuillewaarde voor en na tonen."*

**Antwoord van de AI:**  
De AI legde Basis 5 (een nieuwe koersdag toevoegen) eerst uit in gewone mensentaal en gaf daarna concrete denkhints voor een nieuwe functie `voeg_dag_toe(aandelen)`: met een `for`-lus door `aandelen` lopen, per aandeel met een `while True`-lus een positief kommagetal (`float`) inlezen en valideren (rekening houdend met punt of komma), en de nieuwe koers met `.append()` achteraan `aandelen[naam]["koersen"]` toevoegen, gevolgd door optie 5 in het hoofdmenu.

### Prompt 31 (4 december 2026)
**Mijn prompt:**  
*"Hoe kan ik onderdeel 4 (`verhandel_aandelen`) zo aanpassen dat de gebruiker bij onvoldoende cash of te weinig aandelen meteen opnieuw kan proberen zonder terug naar het hoofdmenu te worden gestuurd, maar wel met de optie om te annuleren?"*

**Antwoord van de AI:**  
De AI stelde voor om de volledige transactie in `verhandel_aandelen` binnen een extra `while True:`-lus te plaatsen. Wanneer een aankoop of verkoop lukt, wordt die lus verlaten met `break`. Als er onvoldoende saldo of aandelen zijn, blijft de lus actief zodat de gebruiker meteen een kleiner aantal of ander aandeel kan kiezen. Daarnaast raadde de AI aan om bij de eerste vraag ook `'stop'` als optie toe te voegen (`return cash`), zodat de gebruiker nooit vast komt te zitten als hij te weinig cash heeft om nog iets te kunnen kopen.

**Wat ik zelf heb aangepast:**  
Ik heb deze structuur geïntegreerd in mijn bestaande functie `verhandel_aandelen`, de commentaarregels in mijn eigen woorden herschreven en gecontroleerd of `cash` in alle situaties (ook bij `'stop'`) correct wordt teruggegeven aan het hoofdmenu.

---

### Prompt 32 (4 december 2026)
**Mijn prompt:**  
*"Bij optie 3 (`toon_portefeuille_waarde`) tel ik het cashsaldo wel mee in de totale portefeuillewaarde, maar in het overzicht met percentages eronder staan alleen de aandelen. Hoe zorg ik dat cash daar ook bij staat zodat alles samen optelt tot 100%, en waar in mijn bestaande 3-lagige structuur voeg ik dat het best toe?"*

**Antwoord van de AI:**  
De AI wees erop dat ik onderaan in de functie `toon_portefeuille_waarde(aandelen, cash)`, vlak na de `for`-lus die alle aandelen overloopt, het percentage van het cashgeld kan berekenen met `(cash / totale_waarde) * 100` en dat op dezelfde manier met een `f-string` op 2 decimalen kan printen. Daarnaast hielp de AI met het netjes ordenen van de 3-lagige opbouw in mijn bestand (startgegevens bovenaan, losse functies met docstrings in het midden en het keuzemenu onderaan).

**Wat ik zelf heb aangepast:**  
Ik heb de berekening voor het cashpercentage toegevoegd aan `toon_portefeuille_waarde`, alle 4 mijn functies nagekeken op inspringing (indentatie) binnen de 3-lagige opbouw en een klein typfoutje in mijn kopregel (`1T/M 4` naar `1 T/M 4`) gecorrigeerd.

### Prompt 33 (4 december 2026)
**Mijn prompt:**  
*"Eigenlijk snap ik niet wat ze willen bij 5. Je moet dus letterlijk gewoon zelf nieuwe slotkoersen als gebruiker gaan ingeven?"*

**Antwoord van de AI:**  
De AI bevestigde dat dit inderdaad letterlijk de bedoeling is: de gebruiker voert per aandeel handmatig een nieuwe slotkoers in (bijv. voor dag 7), waarna die met `.append()` achteraan de lijst `"koersen"` van elk aandeel wordt toegevoegd, zodat opties 1 t/m 4 daarna automatisch met die nieuwe dag meerekenen.

### Prompt 33 (4 december 2026)
**Mijn prompt:**  
*"Ik wil nu beginnen aan basispunt 5: een nieuwe koersdag toevoegen waarbij de gebruiker voor elk aandeel een nieuwe slotkoers ingeeft. Ik weet dat ik met een `for`-lus door mijn dictionary `aandelen` moet lopen, maar hoe voeg ik het nieuwe getal achteraan de bestaande lijst met koersen toe?"*

**Antwoord van de AI:**  
De AI legde uit dat de koersen van elk aandeel in een gewone Python-lijst (`list`) staan onder `aandelen[naam]["koersen"]`, en dat ik daar met de lijstmethode `.append(nieuwe_koers)` eenvoudig een extra element achteraan kan toevoegen zonder de oude dagen te overschrijven.

---

### Prompt 34 (4 december 2026)
**Mijn prompt:**  
*"Bij `voeg_dag_toe(aandelen)` werkt `.isdigit()` niet voor de invoercontrole omdat een beurskoers een kommagetal is (zoals `54.80`), en sommige gebruikers typen ook een komma in plaats van een punt (`54,80`). Hoe controleer ik met enkel leerstof uit hoofdstuk 1 t/m 5 of de invoer een geldig kommagetal is zonder dat `float()` crasht?"*

**Antwoord van de AI:**  
De AI gaf als slimme oplossing met basisfuncties uit H1–H5 om eerst met `.replace(",", ".")` een eventuele komma om te zetten naar een punt, en vervolgens op een tijdelijke kopie met `.replace(".", "", 1).isdigit()` te testen of de tekst na het weglaten van maximaal één decimaal punt alleen uit cijfers bestaat, gevolgd door een controle of `float(invoer) > 0`.

---

### Prompt 35 (4 december 2026)
**Mijn prompt:**  
*"Voor mijn uitbreiding kies ik ervoor om met `random` 30 extra dagen te simuleren waarin elke koers dagelijks tussen -3% en +3% verandert. Welke functie uit de `random`-module geeft een willekeurig kommagetal tussen -0.03 en +0.03, en hoe reken ik daarmee de nieuwe koers uit?"*

**Antwoord van de AI:**  
De AI stelde voor om bovenaan mijn bestand `import random` te zetten en `random.uniform(-0.03, 0.03)` te gebruiken, omdat die functie zowel negatieve als positieve kommagetallen binnen dat bereik genereert. Voor de nieuwe koers gaf de AI de formule `vorige_koers * (1 + verandering)` binnen een dubbele `for`-lus (`for dag in range(30):` en daarbinnen `for naam in aandelen:`).

---

### Prompt 36 (4 december 2026)
**Mijn prompt:**  
*"Tijdens het testen van mijn 30-dagen-simulatie zag ik dat de nieuwe koersen in de lijst heel lange kommagetallen worden (zoals `55.8392014`). Hoe zorg ik dat die netjes op 2 decimalen worden opgeslagen en dat de totale waarde van de portefeuille voor en na de simulatie vergeleken wordt?"*

**Antwoord van de AI:**  
De AI raadde aan om de nieuwe koers voor het opslaan af te ronden met `round(nieuwe_koers, 2)` voordat ik `.append()` gebruik. Om de waarde voor en na te vergelijken legde de AI uit dat ik vóór de `range(30)`-lus een `for`-lus zet om `waarde_voor` te berekenen (startend bij `cash`), en na de simulatielus nog eens dezelfde berekening doe voor `waarde_na`, inclusief het verschil in euro en procent (`:+.2f`).

---

### Prompt 37 (4 december 2026)
**Mijn prompt:**  
*"Ik heb nu al mijn functies voor onderdelen 1 t/m 5 en de uitbreiding klaar. Hoe integreer ik optie 5 en optie 6 netjes in mijn bestaande `while True:`-keuzemenu onderaan, en moet ik bij `voeg_dag_toe(aandelen)` of `simuleer_30_dagen(aandelen, cash)` een `return` gebruiken?"*

**Antwoord van de AI:**  
De AI legde uit dat ik in het hoofdmenu gewoon `elif keuze == "5":` en `elif keuze == "6":` kan toevoegen en het bereik in de tekst kan aanpassen naar `(0-6)`. Omdat een dictionary (`aandelen`) aanpasbaar (*mutable*) is in Python en `cash` bij deze twee functies niet verandert, hoeven ze geen `return` te hebben — in tegenstelling tot `verhandel_aandelen` waar `cash` wel wijzigt.