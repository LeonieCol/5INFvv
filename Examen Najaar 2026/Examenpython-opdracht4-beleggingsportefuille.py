import random  # We importeren random om willekeurige koersschommelingen te simuleren (nodig voor uitbreiding 6)

# ==========================================
# 1. STARTGEGEVENS
# ==========================================
# Geneste dictionary met per aandeel het aantal stuks in bezit en een lijst met historische slotkoersen
aandelen = {
    "TechNova":   {"aantal": 10, "koersen": [52.10, 53.40, 51.80, 54.90, 56.20, 55.70]},
    "GreenPower": {"aantal": 25, "koersen": [18.30, 18.10, 17.60, 17.90, 17.20, 16.80]},
    "FoodCorp":   {"aantal": 15, "koersen": [33.00, 33.50, 33.20, 34.10, 34.00, 34.60]},
}
cash = 500.0            # Beschikbaar geld op de rekening om aandelen mee te kopen
transactiekost = 2.50   # Vaste kost die bij elke aan- of verkoop wordt aangerekend


# ==========================================
# 2. HULPFUNCTIES & ONDERDELEN 1 T/M 6
# ==========================================

# Hulpfunctie: berekent de totale waarde van de portefeuille (aandelen + cash).
# Door dit in een aparte functie te zetten, vermijden we dubbele code in onderdelen 3 en 6.
def bereken_totale_waarde(aandelen, cash):
    """Berekent de som van alle aandelen (aan hun laatste slotkoers) plus het cashsaldo en geeft dit terug."""
    totale_waarde = cash  # We starten het totaal meteen met het beschikbare cashgeld

    # We overlopen elk aandeel in de dictionary om de huidige waarde ervan bij het totaal op te tellen
    for naam in aandelen:
        stuks = aandelen[naam]["aantal"]              # Aantal stuks dat we van dit aandeel bezitten
        laatste_koers = aandelen[naam]["koersen"][-1] # Index -1 pakt altijd de meest recente koers uit de lijst
        totale_waarde = totale_waarde + (stuks * laatste_koers)

    return totale_waarde  # Het berekende eindtotaal teruggeven aan de oproepende functie


# 1. Deze functie berekent en toont per aandeel de gemiddelde, hoogste en laagste koers.
def toon_statistieken(aandelen):
    """Toont voor elk aandeel de gemiddelde, hoogste en laagste koers zonder sum(), max() of min() te gebruiken."""
    hoogste_van_alle = 0  # Houdt het algemene koersrecord bij om als return-waarde terug te geven

    # Buitenste lus: loopt één voor één door alle aandelen ("TechNova", "GreenPower", "FoodCorp")
    for naam in aandelen:
        koersen = aandelen[naam]["koersen"]  # Haalt de volledige lijst met koersen van dit aandeel op

        # Startwaarden klaarzetten voor dit specifieke aandeel (we starten bij dag 1 = index 0)
        totaal = 0
        hoogste = koersen[0]
        laagste = koersen[0]

        # Binnenste lus: bekijkt elke koers in de lijst apart (zelf rekenen zonder sum/max/min)
        for koers in koersen:
            totaal = totaal + koers      # Alle koersen optellen om straks het gemiddelde te berekenen
            if koers > hoogste:          # Is deze koers hoger dan het huidige hoogste record?
                hoogste = koers          # Dan wordt dit de nieuwe hoogste koers
            if koers < laagste:          # Is deze koers lager dan het huidige laagste record?
                laagste = koers          # Dan wordt dit de nieuwe laagste koers

        # Gemiddelde berekenen door de som te delen door het aantal dagen in de lijst
        gemiddelde = totaal / len(koersen)

        # Resultaten netjes op 2 decimalen printen met een f-string
        print(f"{naam}: gemiddelde = €{gemiddelde:.2f}, hoogste = €{hoogste:.2f}, laagste = €{laagste:.2f}")

        # Controleren of dit aandeel de allerhoogste koers van de hele portefeuille had
        if hoogste > hoogste_van_alle:
            hoogste_van_alle = hoogste

    return hoogste_van_alle


# 2. Deze functie berekent het rendement per aandeel en bepaalt het beste en slechtste aandeel.
def toon_rendement(aandelen):
    """Berekent het procentueel rendement tussen de eerste en laatste koers en geeft winnaar en verliezer terug."""
    # Extreme startwaarden zodat zelfs bij verlies (negatief %) het eerste aandeel meteen als vergelijkingspunt geldt
    beste_aandeel = ""
    beste_rendement = -999999
    slechtste_aandeel = ""
    slechtste_rendement = 999999

    # Elk aandeel in de dictionary overlopen
    for naam in aandelen:
        koersen = aandelen[naam]["koersen"]
        eerste_dag = koersen[0]   # Eerste koers uit de lijst (index 0)
        laatste_dag = koersen[-1] # Laatste koers uit de lijst (index -1)

        # Formule procentuele stijging/daling: ((nieuw - oud) / oud) * 100
        rendement = ((laatste_dag - eerste_dag) / eerste_dag) * 100
        print(f"{naam}: rendement = {rendement:.2f}%")

        # Checken of dit aandeel het hoogste rendement tot nu toe heeft
        if rendement > beste_rendement:
            beste_rendement = rendement
            beste_aandeel = naam

        # Checken of dit aandeel het laagste rendement tot nu toe heeft
        if rendement < slechtste_rendement:
            slechtste_rendement = rendement
            slechtste_aandeel = naam

    # Pas NADAT alle aandelen vergeleken zijn, printen we de winnaar en verliezer
    print(f"Beste aandeel: {beste_aandeel} ({beste_rendement:.2f}%)")
    print(f"Slechtste aandeel: {slechtste_aandeel} ({slechtste_rendement:.2f}%)")
    return beste_aandeel, slechtste_aandeel


# 3. Deze functie toont de totale waarde van de portefeuille en berekent welk percentage elk onderdeel inneemt.
def toon_portefeuille_waarde(aandelen, cash):
    """Toont de totale portefeuillewaarde en het percentage per aandeel en cash, en geeft het totaal terug."""
    # Eerst de totale waarde opvragen via onze hulpfunctie (we hebben eerst het totaal nodig voor de percentages)
    totale_waarde = bereken_totale_waarde(aandelen, cash)
    print(f"Totale waarde van de portefeuille: €{totale_waarde:.2f}")

    # Nu het totaal bekend is, berekenen we voor elk aandeel hoeveel % het van het geheel uitmaakt
    for naam in aandelen:
        stuks = aandelen[naam]["aantal"]
        laatste_koers = aandelen[naam]["koersen"][-1]
        waarde_aandeel = stuks * laatste_koers  # Huidige totale waarde van dit ene aandeel

        percentage = (waarde_aandeel / totale_waarde) * 100
        print(f"- {naam}: {percentage:.2f}% van de totale waarde (€{waarde_aandeel:.2f})")

    # Ook berekenen hoeveel % van de portefeuille uit cash bestaat (zodat alles samen 100% vormt)
    percentage_cash = (cash / totale_waarde) * 100
    print(f"- Cash (€{cash:.2f}): {percentage_cash:.2f}% van de totale waarde")
    return totale_waarde


# 4. Deze functie regelt het kopen en verkopen van aandelen inclusief invoercontrole en geeft het nieuwe cashsaldo terug.
def verhandel_aandelen(aandelen, cash, transactiekost):
    """Laat de gebruiker aandelen kopen of verkopen aan de laatste koers en geeft het bijgewerkte cashsaldo terug."""
    # Buitenste while-lus: zorgt ervoor dat de gebruiker bij onvoldoende cash of aandelen meteen opnieuw kan proberen
    while True:
        # Stap 1: Actie opvragen met invoercontrole
        while True:
            # .strip() verwijdert spaties voor/na, .lower() zet alles in kleine letters
            actie = input("Wil je aandelen kopen, verkopen of annuleren? (typ 'kopen', 'verkopen' of 'stop'): ").strip().lower()

            # Bij 'stop' verlaten we de functie onmiddellijk met het ongewijzigde cashsaldo
            if actie == "stop":
                print("Transactie geannuleerd.")
                return cash

            # Als de gebruiker iets anders typt dan kopen of verkopen, vragen we opnieuw
            if actie != "kopen" and actie != "verkopen":
                print("Ongeldige keuze. Kies 'kopen', 'verkopen' of 'stop'.")
                continue
            break  # Geldige actie gekozen, dus we verlaten lus 1

        # Stap 2: Aandeel opvragen en controleren of het bestaat in de dictionary
        while True:
            invoer_aandeel = input("Welk aandeel wil je verhandelen? (TechNova, GreenPower, FoodCorp): ").strip()
            gekozen_aandeel = ""

            # We vergelijken ongeacht hoofdletters, maar bewaren de exacte sleutelnaam uit de dictionary
            for naam in aandelen:
                if naam.lower() == invoer_aandeel.lower():
                    gekozen_aandeel = naam

            # Bleef gekozen_aandeel leeg? Dan bestaat de naam niet
            if gekozen_aandeel == "":
                print("Fout: dit aandeel bestaat niet in je portefeuille.")
                continue
            break  # Geldig aandeel gekozen, dus we verlaten lus 2

        # Stap 3: Aantal stuks opvragen en controleren of het een positief geheel getal is
        while True:
            aantal_tekst = input("Hoeveel stuks wil je verhandelen?: ").strip()

            # .isdigit() voorkomt dat het programma crasht als iemand tekst of kommagetallen typt
            if not aantal_tekst.isdigit():
                print("Fout: je moet een geldig positief geheel getal ingeven.")
                continue

            aantal_stuks = int(aantal_tekst)  # Tekst omzetten naar een echt geheel getal (integer)
            if aantal_stuks <= 0:
                print("Fout: het aantal stuks moet groter zijn dan 0.")
                continue
            break  # Geldig aantal gekozen, dus we verlaten lus 3

        # Meest recente koers van het gekozen aandeel ophalen
        laatste_koers = aandelen[gekozen_aandeel]["koersen"][-1]

        # Situatie A: Aandelen KOPEN
        if actie == "kopen":
            totale_kost = (aantal_stuks * laatste_koers) + transactiekost  # Aankoopprijs + vaste transactiekost

            # Controleren of er genoeg cash op de rekening staat
            if totale_kost <= cash:
                cash = cash - totale_kost  # Bedrag van cash aftrekken
                aandelen[gekozen_aandeel]["aantal"] = aandelen[gekozen_aandeel]["aantal"] + aantal_stuks  # Stuks bijtellen
                print(f"Aankoop geslaagd! Je kocht {aantal_stuks} stuks {gekozen_aandeel} voor €{totale_kost:.2f} (incl. €{transactiekost:.2f} transactiekost).")
                print(f"Nieuw cashsaldo: €{cash:.2f}")
                break  # Transactie voltooid: we stappen uit de grote buitenste while-lus
            else:
                print(f"Onvoldoende cash! Deze aankoop kost €{totale_kost:.2f}, maar je hebt slechts €{cash:.2f}.")
                print("Probeer opnieuw met een kleiner aantal of kies een ander aandeel.\n")

        # Situatie B: Aandelen VERKOPEN
        elif actie == "verkopen":
            huidig_bezit = aandelen[gekozen_aandeel]["aantal"]  # Opzoeken hoeveel stuks we momenteel hebben

            # Controleren of we niet meer willen verkopen dan we bezitten
            if aantal_stuks <= huidig_bezit:
                opbrengst = (aantal_stuks * laatste_koers) - transactiekost  # Verkoopbedrag min transactiekost

                # Voorkomen dat je verlies maakt als de verkoopwaarde kleiner is dan de €2,50 transactiekost
                if opbrengst < 0:
                    print(f"Verkoop geannuleerd: de opbrengst is kleiner dan de transactiekost van €{transactiekost:.2f}.")
                    print("Probeer opnieuw met een groter aantal stuks.\n")
                else:
                    cash = cash + opbrengst  # Opbrengst bij cash optellen
                    aandelen[gekozen_aandeel]["aantal"] = huidig_bezit - aantal_stuks  # Verkochte stuks aftrekken
                    print(f"Verkoop geslaagd! Je verkocht {aantal_stuks} stuks {gekozen_aandeel} voor €{opbrengst:.2f} (na aftrek van €{transactiekost:.2f} transactiekost).")
                    print(f"Nieuw cashsaldo: €{cash:.2f}")
                    break  # Transactie voltooid: we stappen uit de grote buitenste while-lus
            else:
                print(f"Onvoldoende aandelen! Je wilt {aantal_stuks} stuks verkopen, maar je bezit maar {huidig_bezit} stuks {gekozen_aandeel}.")
                print("Probeer opnieuw met een kleiner aantal.\n")

    # Nieuw cashsaldo teruggeven (nodig omdat getallen in Python buiten een functie niet automatisch mee veranderen)
    return cash


# 5. Deze functie vraagt voor elk aandeel een nieuwe slotkoers en voegt die toe aan de koersenlijst.
def voeg_dag_toe(aandelen):
    """Vraagt voor elk aandeel een nieuwe slotkoers op en voegt deze achteraan de lijst toe."""
    print("--- Nieuwe koersdag toevoegen ---")

    # Voor elk aandeel in de dictionary vragen we een nieuwe koers
    for naam in aandelen:
        huidige_koers = aandelen[naam]["koersen"][-1]  # Laatste koers ophalen als richtlijn voor de gebruiker

        # Blijven vragen tot een geldig positief kommagetal wordt ingegeven
        while True:
            invoer = input(f"Geef de nieuwe slotkoers voor {naam} (vorige was €{huidige_koers:.2f}): ").strip()
            invoer = invoer.replace(",", ".")  # Belgische komma automatisch omzetten naar een Python-punt

            # Controleren of het een geldig kommagetal is (maximaal 1 punt verwijderen en checken of de rest cijfers zijn)
            if invoer.replace(".", "", 1).isdigit():
                nieuwe_koers = float(invoer)  # Tekst omzetten naar een kommagetal (float)

                if nieuwe_koers > 0:
                    aandelen[naam]["koersen"].append(nieuwe_koers)  # Nieuwe koers achteraan de lijst toevoegen
                    print(f"Slotkoers €{nieuwe_koers:.2f} toegevoegd voor {naam}.")
                    break  # Geldige koers ingevoerd, door naar het volgende aandeel
                else:
                    print("Fout: de koers moet groter zijn dan €0.00.")
            else:
                print("Fout: geef een geldig positief getal in (bijvoorbeeld 54.80).")

    print("\nAlle nieuwe slotkoersen zijn opgeslagen!")


# 6. Uitbreiding: Simuleert 30 extra beursdagen met dagelijkse schommelingen tussen -3% en +3%.
def simuleer_30_dagen(aandelen, cash):
    """Simuleert 30 beursdagen met een dagelijkse verandering tussen -3% en +3% en geeft het verschil in waarde terug."""
    # Stap 1: Totale waarde van de portefeuille berekenen VOOR de simulatie start
    waarde_voor = bereken_totale_waarde(aandelen, cash)

    # Stap 2: 30 dagen simuleren (buitenste lus telt de 30 dagen af)
    for dag in range(30):
        # Binnenste lus past op elke gesimuleerde dag elk aandeel aan
        for naam in aandelen:
            vorige_koers = aandelen[naam]["koersen"][-1]    # Koers van de vorige dag ophalen
            verandering = random.uniform(-0.03, 0.03)         # Willekeurig kommagetal tussen -3% (-0.03) en +3% (+0.03)
            nieuwe_koers = vorige_koers * (1 + verandering)   # Nieuwe koers berekenen
            aandelen[naam]["koersen"].append(round(nieuwe_koers, 2))  # Afronden op 2 decimalen en achteraan toevoegen

    # Stap 3: Totale waarde berekenen NA de 30 gesimuleerde dagen
    waarde_na = bereken_totale_waarde(aandelen, cash)
    verschil = waarde_na - waarde_voor                     # Winst of verlies in euro's
    verschil_procent = (verschil / waarde_voor) * 100      # Winst of verlies in procenten

    # Stap 4: Overzicht tonen (met :+.2f zodat er altijd een + of - voor het verschil staat)
    print("--- Resultaat na 30 gesimuleerde beursdagen ---")
    for naam in aandelen:
        print(f"- {naam}: nieuwe slotkoers = €{aandelen[naam]['koersen'][-1]:.2f}")

    print(f"\nPortefeuillewaarde VOOR simulatie: €{waarde_voor:.2f}")
    print(f"Portefeuillewaarde NA simulatie:   €{waarde_na:.2f}")
    print(f"Verschil: €{verschil:+.2f} ({verschil_procent:+.2f}%)")
    return verschil


# ==========================================
# 3. HOOFDMENU (WHILE-LUS)
# ==========================================
# Oneindige while-lus houdt het programma draaiende tot de gebruiker voor '0' kiest
while True:
    print("\n--- BELEGGINGSPORTEFEUILLE MENU ---")
    print("1. Gemiddelde, hoogste en laagste koers per aandeel tonen")
    print("2. Rendement (%) en beste/slechtste aandeel tonen")
    print("3. Totale waarde van de portefeuille en verdeling (%) tonen")
    print("4. Aandelen kopen of verkopen")
    print("5. Nieuwe dag toevoegen (slotkoersen ingeven)")
    print("6. 30 extra beursdagen simuleren (-3% tot +3%)")
    print("0. Stoppen")

    keuze = input("Maak je keuze (0-6): ").strip()  # Keuze van de gebruiker opvragen
    print()

    # Juiste functie aanroepen op basis van de menukeuze
    if keuze == "1":
        toon_statistieken(aandelen)
    elif keuze == "2":
        toon_rendement(aandelen)
    elif keuze == "3":
        toon_portefeuille_waarde(aandelen, cash)
    elif keuze == "4":
        # We vangen het nieuwe cashsaldo op met 'cash =' omdat return een aangepaste waarde terugstuurt
        cash = verhandel_aandelen(aandelen, cash, transactiekost)
    elif keuze == "5":
        voeg_dag_toe(aandelen)
    elif keuze == "6":
        simuleer_30_dagen(aandelen, cash)
    elif keuze == "0":
        print("Programma afgesloten. Tot ziens!")
        break  # Breekt uit de oneindige while-lus zodat het programma stopt
    else:
        # Invoercontrole voor het hoofdmenu: vangt ongeldige getallen of tekst op
        print("Ongeldige keuze. Typ een getal van 0 tot en met 6.")