from fastapi import FastAPI, HTTPException
import uvicorn

app = FastAPI()

produkty = {
    123: {"id": 123, "name": "Laptop", "price": 4500.00},
    124: {"id": 124, "name": "Myszka", "price": 120.00}
}

@app.get("/products/{id}")
def pobierz_produkt(id: int):
    print(f"--> Ktoś pyta o produkt nr: {id}")
    if id not in produkty:
        print(f"--> BŁĄD: Nie ma produktu nr {id}!")
        raise HTTPException(status_code=404, detail="Produkt nie istnieje")

    print(f"--> SUKCES: Wysyłam dane produktu {id}")
    return produkty[id]

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8001)