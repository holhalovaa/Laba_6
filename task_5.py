from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional
import uvicorn

app = FastAPI()

# Модели БЕЗ id (id будет добавляться автоматически)
class UserCreate(BaseModel):
    name: str
    age: Optional[int] = None
    email: str

class ProductCreate(BaseModel):
    title: str
    price: float
    available: bool = True

# Модели с id (для ответа)
class User(UserCreate):
    id: int

class Product(ProductCreate):
    id: int

# Данные в памяти
users = []
products = []
user_id_counter = 1
product_id_counter = 1

@app.get("/")
def home():
    return {
        "message": "Pydantic пример",
        "users_count": len(users),
        "products_count": len(products)
    }

@app.post("/users/")
def add_user(user: UserCreate):
    global user_id_counter
    # Создаем пользователя с id
    user_with_id = User(
        id=user_id_counter,
        name=user.name,
        age=user.age,
        email=user.email
    )
    users.append(user_with_id.dict())
    user_id_counter += 1
    return user_with_id

@app.get("/users/")
def get_users():
    return users

@app.post("/products/")
def add_product(product: ProductCreate):
    global product_id_counter
    # Создаем продукт с id
    product_with_id = Product(
        id=product_id_counter,
        title=product.title,
        price=product.price,
        available=product.available
    )
    products.append(product_with_id.dict())
    product_id_counter += 1
    return product_with_id

@app.get("/products/")
def get_products():
    return products

# Простая проверка
@app.post("/check/")
def check_data(user: UserCreate, product: ProductCreate):
    return {
        "user_name_length": len(user.name),
        "product_price": product.price,
        "is_available": product.available
    }

if __name__ == "__main__":
    print("✅ Сервер запущен: http://127.0.0.1:8002")
    print("📖 Swagger: http://127.0.0.1:8002/docs")
    uvicorn.run(app, host="127.0.0.1", port=8002)