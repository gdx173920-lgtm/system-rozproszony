# System Rozproszony - REST API

## Wymagania
* Python 3.x
* Biblioteki: `fastapi`, `uvicorn`, `httpx`

## Instalacja i uruchomienie
1. Zainstaluj wymagane pakiety:
   `py -m pip install fastapi uvicorn httpx`
2. Uruchom Serwis Produktów (port 8001) w pierwszym terminalu:
   `cd serwis-produktow`
   `py app.py`
3. Uruchom Serwis Magazynowy (port 8002) w drugim terminalu:
   `cd serwis-magazynowy`
   `py app.py`
