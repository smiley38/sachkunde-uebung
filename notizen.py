def notiz_erstellen(thema, inhalt):
    return {"thema": thema, "inhalt": inhalt}


def notizen_filtern(notizen, thema):
    return [n for n in notizen if n["thema"] == thema]


if __name__ == "__main__":
    notizen = [
        notiz_erstellen("Biologie", "Zellen bestehen aus Zellkern und Zytoplasma."),
        notiz_erstellen("Chemie", "H2O ist die chemische Formel fuer Wasser."),
        notiz_erstellen("Biologie", "Photosynthese findet in Chloroplasten statt."),
    ]

    bio = notizen_filtern(notizen, "Biologie")
    print(f"{len(bio)} Biologie-Notizen gefunden.")
