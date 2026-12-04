# =============================
# 1. Startgegevens klaarzetten: 
# =============================
aandelen = {
    "TechNova":   {"aantal": 10, "koersen": [52.10, 53.40, 51.80, 54.90, 56.20, 55.70]},
    "GreenPower": {"aantal": 25, "koersen": [18.30, 18.10, 17.60, 17.90, 17.20, 16.80]},
    "FoodCorp":   {"aantal": 15, "koersen": [33.00, 33.50, 33.20, 34.10, 34.00, 34.60]},
}
cash = 500.0
transactiekost = 2.50

# ================================
# 2. FUNCTIES (ONDERDELEN 1T/M 4)
# ================================


# 1. Deze functie berekent en toont per aandeel de gemiddelde, hoogste en laagste koers.
def toon_statistieken(aandelen):
    """Toont voor elk aandeel in de dictionary de gemiddelde, hoogste en laagste koers."""
    # We doorlopen de dictionary met een for-lus, zodat we geen aparte variabelen per aandeel hoeven te maken.
    for naam in aandelen:  # Voorbeeld ronde 1: naam = "TechNova"
        koersen = aandelen[naam]["koersen"]  # Haalt de lijst [52.10, 53.40, 51.80, 54.90, 56.20, 55.70] op.

        # Startwaarden klaarzetten voor dit aandeel: we starten bij de eerste koers (index 0) om mee te kunnen vergelijken
        totaal = 0
        hoogste = koersen[0]
        laagste = koersen[0]

        # Elk getal in de lijst 'koersen' één voor één bekijken
        for koers in koersen:
            totaal = totaal + koers      # Alle koersen optellen voor het gemiddelde
            if koers > hoogste:          # Is deze koers hoger dan het huidige record?
                hoogste = koers
            if koers < laagste:          # Is deze koers lager dan het huidige laagsterecord?
                laagste = koers

        gemiddelde = totaal / len(koersen)

        # Resultaat tonen met 2 decimalen (verplichte bouwsteen: f-string)
        print(f"{naam}: gemiddelde = {gemiddelde:.2f}, hoogste = {hoogste:.2f}, laagste = {laagste:.2f}")


# 2. Deze functie berekent het rendement per aandeel en toont het beste en slechtste aandeel.
def toon_rendement(aandelen):
    """Berekent het procentueel rendement tussen de eerste en laatste koers en toont de winnaar en verliezer."""
    # Startwaarden klaarzetten om het beste en slechtste aandeel te onthouden.
    # We kiezen extreme startgetallen (-999999 en 999999), zodat zelfs als alle aandelen verlies maken (negatief %), het eerste aandeel toch wint.
    beste_aandeel = ""
    beste_rendement = -999999
    slechtste_aandeel = ""
    slechtste_rendement = 999999

    # We doorlopen de dictionary een keer per aandeel
    for naam in aandelen:
        koersen = aandelen[naam]["koersen"]

        # Eerste en allerlaatste koers uit de lijst halen (index 0 = eerste, index -1 = laatste)
        eerste_dag = koersen[0]
        laatste_dag = koersen[-1]

        # Formule voor procentueel rendement: ((nieuw - oud) / oud) * 100
        rendement = ((laatste_dag - eerste_dag) / eerste_dag) * 100
        print(f"{naam}: rendement = {rendement:.2f}%")

        # Controleren of dit aandeel een hoger rendement heeft dan het huidige beste aandeel
        if rendement > beste_rendement:
            beste_rendement = rendement  # Nieuw hoogste percentage opslaan
            beste_aandeel = naam         # De naam van dit aandeel onthouden

        # Controleren of dit aandeel een lager rendement heeft dan het huidige slechtste aandeel
        if rendement < slechtste_rendement:
            slechtste_rendement = rendement  # Nieuw laagste percentage opslaan
            slechtste_aandeel = naam         # De naam van dit aandeel opslaan

    # Pas NADAT de lus alle aandelen heeft vergeleken, tonen we de winnaar en verliezer:
    print(f"Beste aandeel: {beste_aandeel} ({beste_rendement:.2f}%)")
    print(f"Slechtste aandeel: {slechtste_aandeel} ({slechtste_rendement:.2f}%)")


# 3. Deze functie berekent de totale waarde van de portefeuille en de verdeling in procenten.
def toon_portefeuille_waarde(aandelen, cash):
    """Berekent de totale waarde van aandelen plus cash en toont het aandeel in % per positie."""
    # Deel 1: Totale waarde berekenen (we starten meteen met het cashgeld op onze rekening)
    totale_waarde = cash

    # We lopen één keer door alle aandelen in de dictionary
    for naam in aandelen:
        stuks = aandelen[naam]["aantal"]             # Aantal stuks van dit aandeel (is een gewoon getal, dus geen lus nodig!)
        laatste_koers = aandelen[naam]["koersen"][-1] # De meest recente koers van dit aandeel

        # Waarde van dit specifieke aandeel berekenen en optellen bij het totaal
        waarde_aandeel = stuks * laatste_koers
        totale_waarde = totale_waarde + waarde_aandeel

    # Pas ná de lus is alles opgeteld en printen we de totale waarde (met 2 decimalen)
    print(f"Totale waarde van de portefeuille: €{totale_waarde:.2f}")

    # Deel 2: Nu we het totaal kennen, berekenen we voor elk aandeel hoeveel % dit is van de totale portefeuille
    for naam in aandelen:
        stuks = aandelen[naam]["aantal"]
        laatste_koers = aandelen[naam]["koersen"][-1]
        waarde_aandeel = stuks * laatste_koers

        # Formule: (deel / geheel) * 100
        percentage = (waarde_aandeel / totale_waarde) * 100
        print(f"- {naam}: {percentage:.2f}% van de totale waarde")


# 4. Deze functie regelt het kopen en het verkopen van aandelen en geeft het nieuwe cashsaldo terug.
def verhandel_aandelen(aandelen, cash, transactiekost):
    """Laat de gebruiker aandelen kopen of verkopen aan de laatste slotkoers en geeft het bijgewerkte cashsaldo terug."""
    # We vragen of de gebruiker wil kopen of verkopen
    while True:
        actie = input("Wil je aandelen kopen of verkopen? (typ hier 'kopen' of 'verkopen'): ").lower()

        # Eerst controleren of de invoer wel geldig is
        if actie != 'kopen' and actie != 'verkopen':
            print("Ongeldige keuze. Kies 'kopen' of 'verkopen'.")
            continue
        break

    # We vragen om welk aandeel het gaat en zoeken het op in de dictionary (ongeacht hoofdletters)
    while True:
        invoer_aandeel = input("Welk aandeel wil je verhandelen? (TechNova, GreenPower, FoodCorp): ")
        gekozen_aandeel = ""

        for naam in aandelen:
            if naam.lower() == invoer_aandeel.lower():
                gekozen_aandeel = naam  # De exacte naam uit de dictionary bewaren

        if gekozen_aandeel == "":
            print("Fout: dit aandeel bestaat niet in je portefeuille.")
            continue
        break

    # Invoercontrole voor het aantal stuks: mag geen tekst zijn en moet groter dan 0 zijn
    while True:
        aantal_tekst = input("Hoeveel stuks wil je verhandelen?: ")
        if not aantal_tekst.isdigit():
            print("Fout: je moet een geldig positief geheel getal ingeven.")
            continue

        aantal_stuks = int(aantal_tekst)
        if aantal_stuks <= 0:
            print("Fout: het aantal stuks moet groter zijn dan 0.")
            continue
        break

    # De meest recente koers van het gekozen aandeel ophalen (index -1)
    laatste_koers = aandelen[gekozen_aandeel]["koersen"][-1]

    # Situatie A: Aandelen KOPEN
    if actie == "kopen":
        totale_kost = (aantal_stuks * laatste_koers) + transactiekost

        # Controleren of er genoeg cash is voor de aankoop én de transactiekost
        if totale_kost <= cash:
            cash = cash - totale_kost
            aandelen[gekozen_aandeel]["aantal"] = aandelen[gekozen_aandeel]["aantal"] + aantal_stuks
            print(f"Aankoop geslaagd! Je kocht {aantal_stuks} stuks {gekozen_aandeel} voor €{totale_kost:.2f} (incl. €{transactiekost:.2f} transactiekost).")
            print(f"Nieuw cashsaldo: €{cash:.2f}")
        else:
            print(f"Onvoldoende cash! Deze aankoop kost €{totale_kost:.2f}, maar je hebt slechts €{cash:.2f}.")

    # Situatie B: Aandelen VERKOPEN
    elif actie == "verkopen":
        huidig_bezit = aandelen[gekozen_aandeel]["aantal"]

        # Controleren of de gebruiker wel genoeg stuks bezit
        if aantal_stuks <= huidig_bezit:
            opbrengst = (aantal_stuks * laatste_koers) - transactiekost

            # Extra veiligheid: voorkomen dat je verkoopt als de opbrengst lager is dan de transactiekost
            if opbrengst < 0:
                print(f"Verkoop geannuleerd: de opbrengst is kleiner dan de transactiekost van €{transactiekost:.2f}.")
            else:
                cash = cash + opbrengst
                aandelen[gekozen_aandeel]["aantal"] = huidig_bezit - aantal_stuks
                print(f"Verkoop geslaagd! Je verkocht {aantal_stuks} stuks {gekozen_aandeel} voor €{opbrengst:.2f} (na aftrek van €{transactiekost:.2f} transactiekost).")
                print(f"Nieuw cashsaldo: €{cash:.2f}")
        else:
            print(f"Onvoldoende aandelen! Je wilt {aantal_stuks} stuks verkopen, maar je bezit maar {huidig_bezit} stuks {gekozen_aandeel}.")

    # Het bijgewerkte cashsaldo teruggeven aan het hoofdprogramma
    return cash


# ==========================================
# 3. HOOFDMENU (WHILE-LUS)
# ==========================================
while True:
    print("\n--- BELEGGINGSPORTEFEUILLE MENU ---")
    print("1. Gemiddelde, hoogste en laagste koers per aandeel tonen")
    print("2. Rendement (%) en beste/slechtste aandeel tonen")
    print("3. Totale waarde van de portefeuille en verdeling (%) tonen")
    print("4. Aandelen kopen of verkopen")
    print("0. Stoppen")

    keuze = input("Maak je keuze (0-4): ")
    print()  # Lege regel voor een overzichtelijke uitvoer

    if keuze == "1":
        toon_statistieken(aandelen)
    elif keuze == "2":
        toon_rendement(aandelen)
    elif keuze == "3":
        toon_portefeuille_waarde(aandelen, cash)
    elif keuze == "4":
        cash = verhandel_aandelen(aandelen, cash, transactiekost)
    elif keuze == "0":
        print("Programma afgesloten. Tot ziens!")
        break
    else:
        print("Ongeldige keuze. Typ een getal van 0 tot en met 4.")