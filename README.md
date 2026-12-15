# ScoutHelper

Ein Desktop-Materialplaner für Pfadfindergruppen. Wähle einen Zelttyp (z. B. Kohte oder Jurte), füge ihn deiner Planung hinzu und kopiere die aufsummierte Packliste in die Zwischenablage.

## Schnellstart

Voraussetzungen: Python 3, Tkinter und eine grafische Sitzung. Unter Debian/Ubuntu wird Tkinter bei Bedarf über `python3-tk` installiert.

    python -m venv .venv
    # macOS/Linux: source .venv/bin/activate
    # Windows PowerShell: .venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt
    python main.py

1. Zelttyp im Menü auswählen.
2. **ADD to List** klicken; für mehrere Zelte den Schritt wiederholen.
3. **COPY** kopiert die gesamte Materialliste.

Der Plan wird nur für die aktuelle Sitzung gehalten. Beim Schließen der App geht er verloren; kopiere die Liste vorher. Bestehende `material.db`-Dateien werden von der App nicht verändert.

## Entwicklung

`main.py` ist der Standard-Einstiegspunkt. `ctk.py` und `chatgpttkinter.py` sind alternative Oberflächen. Kopflose Tests laufen mit `python -m unittest discover -s tests`; sie öffnen kein Fenster.

## Lizenz

[MIT](LICENSE)

![Materialplanung](https://github.com/user-attachments/assets/bd560454-73c4-4fd0-b992-c5f5bab0c3d6)
![Oberfläche des Materialplaners](https://github.com/user-attachments/assets/13e24e72-88bb-4844-98d3-06516068f10a)
