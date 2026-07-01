from fastapi import FastAPI

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]

@app.get("/products/{product_id}")
def get_product_detail(product_id: int):
    print(f"Nhận request lấy sản phẩm với ID = {product_id}")

    for product in products:
        if product["id"] == product_id:
            print(f"Tìm thấy sản phẩm: {product}")
            return product

    print("Không tìm thấy sản phẩm")
    return {
        "message": "Không tìm thấy sản phẩm"
    }