from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def read_root():
    return {"Hello": "World"}


# @app.get('/hello/{name}/{age}')
# def read_hello(name: str, age: int = 0):
#     return {"Hello": name, "Age": age}


# products = {
#     1: {"name": "iPhone 16", "price": 80000},
#     2: {"name": "Samsung S25", "price": 70000},
#     3: {"name": "MacBook Air", "price": 95000},
# }

# @app.get('/products/{product_id}')
# async def get_product(product_id: int):

#     if product_id not in products:
#         return {"error": "Product not found"}
#     print(f"Fetching product with ID: {product_id}")
#     return products[product_id]


# users = [
#     {"id": 1, "name": "Kalp"},
#     {"id": 2, "name": "Rahul"},
#     {"id": 3, "name": "Amit"},
#     {"id": 4, "name": "Jay"},
#     {"id": 5, "name": "Neha"},
# ]

# @app.get('/users')
# async def get_users(page: int = 1, limit: int = 2):
#     start = (page - 1) * limit
#     end = start + limit
#     return users[start:end]
    
@app.get("/health")
def health():
    return {"status": "ok"}