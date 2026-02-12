#  Movie Project — Movie Database (CLI) + Website Generator

Dieses Projekt ist eine einfache Command-Line Anwendung zur Verwaltung einer persönlichen Filmdatenbank.  
Filme werden lokal in einer **SQLite-Datenbank** gespeichert (über **SQLAlchemy**), Filmdaten werden automatisch über die **OMDb API** geladen, und zusätzlich kann eine **Website (index.html)** aus einer HTML-Template-Datei generiert werden.

---

##  Funktionen

- **Add movie (OMDb)**
  - Benutzer gibt nur den Filmtitel ein
  - Das Programm lädt automatisch:
    - Title
    - Year
    - IMDb Rating
    - Poster URL
  - Speicherung in SQLite

- **List movies**
  - Zeigt alle gespeicherten Filme an

- **Delete movie**
  - Löscht einen Film nach Titel

- **Update movie rating**
  - Manuelles Aktualisieren der Bewertung

- **Statistics**
  - Median
  - Durchschnitt
  - Bester Film
  - Schlechtester Film

- **Random movie**
  - Wählt zufällig einen Film aus

- **Search movie**
  - Suche nach Titel, Jahr oder Bewertung

- **Sort movies**
  - Sortiert Filme nach Bewertung (hoch nach niedrig)

- **Generate website**
  - Erstellt eine Website (`index.html`) basierend auf einem HTML-Template

---

##  Verwendete Technologien

- Python 3
- SQLite
- SQLAlchemy
- Requests
- OMDb API
- HTML / CSS

---

## 📁 Projektstruktur
