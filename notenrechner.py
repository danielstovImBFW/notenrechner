def berechne_durchschnitt(noten):
    summe = 0
    for note in noten:
        summe += note
    durchschnitt = summe / len(noten)
    return durchschnitt

def bewertung(durchschnitt):
    if durchschnitt >= 1.0 and durchschnitt < 1.5:
        return "Sehr gut"
    elif durchschnitt >= 1.5 and durchschnitt < 2.5:
        return "Gut"
    elif durchschnitt >= 2.5 and durchschnitt < 3.5:
        return "Befriedigend"
    elif durchschnitt >= 3.5 and durchschnitt < 4.0:
        return "Ausreichend"
    else:
        return "Ungenügend"
    
noten = [1, 2, 3, 4, 5]
print("Noten:", noten)

ergebnis = berechne_durchschnitt(noten)
print("Durchschnitt:", ergebnis)
print("Bewertung:", bewertung(ergebnis))

print()
print("-- Eigene Noten eingeben --")
eingabe = input("Geben Sie Ihre Noten ein (durch Komma getrennt): ")

if eingabe:
    eigene_noten = [int(n) for n in eingabe.split(",")]
else:
    eigene_noten = []

eigener_durchschnitt = berechne_durchschnitt(eigene_noten)
print("Ihr Durchschnitt:", eigener_durchschnitt)
print("Ihre Bewertung:", bewertung(eigener_durchschnitt))