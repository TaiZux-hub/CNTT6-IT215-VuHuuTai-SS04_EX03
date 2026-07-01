from fastapi import FastAPI, HTTPException

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop", "price": 15000000},
    {"id": 2, "name": "Mouse", "price": 200000},
    {"id": 3, "name": "Keyboard", "price": 500000},
    {"id": 4, "name": "Monitor", "price": 3000000}
]


@app.get("/products")
def get_products(keyword: str | None = None, max_price: float | None = None):
    if max_price is not None and max_price < 0:
        raise HTTPException(
            status_code=400,
            detail="max_price không được âm"
        )

    result = []

    for product in products:
        is_match = True

        if keyword is not None:
            if keyword.lower() not in product["name"].lower():
                is_match = False

        if max_price is not None:
            if product["price"] > max_price:
                is_match = False

        if is_match:
            result.append(product)

    return result