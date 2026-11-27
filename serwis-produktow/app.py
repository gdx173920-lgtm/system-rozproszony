from fastapi import FastAPI, HTTPException
import httpx
import uvicorn

app = FastAPI()

magazyn = {
    123: 15,
    124: 50
}

@app.get("/stock/{productId}")
def pobierz_stan(productId: int):
    print(f"--> Klient pyta o stan magazynowy produktu: {productId}")
    print(f"--> Pytam Serwis Produktów, czy taki produkt w ogóle istnieje...")

    odpowiedz = httpx.get(f"http://127.0.0.1:8001/products/{productId}")

    if odpowiedz.status_code == 404:
        print(f"--> Serwis Produktów mówi, że nie ma takiego produktu. Zwracam błąd 404.")
        raise HTTPException(status_code=404, detail="Produkt nie istnieje")

    ilosc = magazyn.get(productId, 0)
    print(f"--> Produkt istnieje! Zwracam ilość na magazynie: {ilosc}")
    return {"productId": productId, "quantity": ilosc}

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8002)