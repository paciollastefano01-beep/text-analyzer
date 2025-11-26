# TEXT ANALYZER - Mini-progetto Giorno 10
# Stefano - AI Product Builder


def conta_parole(testo):
    """Conta quante parole ci sono nel testo"""
    parole = testo.split()  # divide per spazi
    return len(parole)


def conta_caratteri(testo, con_spazi=True):
    """Conta caratteri (con o senza spazi)"""
    if con_spazi:
        return len(testo)
    else:
        testo_senza_spazi = testo.replace(" ", "")
        return len(testo_senza_spazi)


def conta_vocali(testo):
    """Conta vocali nel testo"""
    contatore = 0
    vocali = "aeiouAEIOU"
    for carattere in testo:
        if carattere in vocali:
            contatore += 1
    return contatore


def parola_piu_lunga(testo):
    """Trova la parola più lunga"""
    parole = testo.split()
    piu_lunga = ""
    for parola in parole:
        if len(parola) > len(piu_lunga):
            piu_lunga = parola
    return piu_lunga


def conta_consonanti(testo):
    contatore = 0
    vocali = "AEIOUaeiou"
    for lettera in testo:
        if lettera.isalpha() and lettera not in vocali:
            contatore += 1
    return contatore


def analizza_testo(testo):
    """Funzione principale - usa tutte le altre"""
    print("\n=== ANALISI TESTO ===")
    print(f'Testo: "{testo}"')
    print()

    num_parole = conta_parole(testo)
    num_caratteri_con_spazi = conta_caratteri(testo, True)
    num_caratteri_senza_spazi = conta_caratteri(testo, False)
    num_vocali = conta_vocali(testo)
    parola_lunga = parola_piu_lunga(testo)
    num_consonanti = conta_consonanti(testo)

    print(f"Parole: {num_parole}")
    print(f"Caratteri con spazi: {num_caratteri_con_spazi}")
    print(f"Caratteri senza spazi: {num_caratteri_senza_spazi}")
    print(f"Vocali: {num_vocali}")
    print(f"Consonanti: {num_consonanti}")
    print(f"Parola più lunga: {parola_lunga}")


def mostra_menu():
    """Mostra menu opzioni"""
    print("\n" + "=" * 40)
    print("  TEXT ANALYZER - by Stefano")
    print("=" * 40)
    print("1. Analizza nuovo testo")
    print("2. Esci")
    print("=" * 40)


def main():
    """Funzione principale che orchestra tutto"""
    print("\n🚀 Benvenuto in TEXT ANALYZER!")

    while True:
        mostra_menu()

        scelta = input("\nScegli opzione (1-2): ").strip()

        if scelta == "1":
            testo = input("\nInserisci il testo da analizzare: ").strip()

            # Controllo che non sia vuoto
            if testo == "":
                print("⚠️ Testo vuoto! Riprova.")
            else:
                # Analizza il testo
                analizza_testo(testo)

        elif scelta == "2":
            print("\n👋 Grazie per aver usato Text Analyzer!")
            print("Creato da Stefano - AI Product Builder\n")
            break  # Esco da loop

        else:
            print("❌ Scelta non valida! Usa 1 o 2.")


# Avvia programma
if __name__ == "__main__":
    main()
