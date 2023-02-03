# Projektseminar

## Installationsanleitung
### 1. Clonen des Git repositorys
`git clone https://gitlab.gwdg.de/jasper.frerichs/projektseminar.git`

### 2. Aufsetzen des Virtual Enviroments

#### Vorraussetzungen:

- Python 3 (getestet unter Version 3.11.1)
- pip

#### Schritte:

1. In das Projektverzeichnis wechseln: `cd <PfadDesVerzeichnis>`
2. Virtual Enviroment mit Namen `venv` mit venv erstellen: `py -m venv venv`
3. Virtual Enviroment aktivieren (Windows Powershell): `.\venv\Scripts\Activate.ps1`
Wenn dieser Schritt erfolgreich ist steht `(venv)` vor dem Prompt
4. Requirements installieren: `pip install -r requirements.txt`
5. Virtual Enviroment deaktivieren `deactivate`

Wenn die Aktivierung aufgrund der Execution Policy von Windows Powershell fehlschlägt, muss diese kurzzeitig geändert werden: `Set-ExecutionPolicy Unrestricted -Scope Process`.
Nach der Deaktivierung des Virtual Enviroments kann diese wieder auf den Default zurückgesetzt werden: `Set-ExecutionPolicy Restricted -Scope Process`.

### 3. Starten der Applikation

`run.py` starten: `.venv\Scripts\python.exe run.py`

## Quellen für Icons:

Alle Icons mit "icons8" im Namen sind von https://icons8.de/