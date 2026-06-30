from fastapi import FastAPI

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop Dell", "price": 15000000},
    {"id": 2, "name": "Chuột Logitech", "price": 350000},
    {"id": 3, "name": "Bàn phím cơ", "price": 1200000}
]

@app.get("/products/{product_id}")
def get_product_detail(product_id: int):

    for product in products:
        if product["id"] == product_id:
            return product

    return {
        "message": "Không tìm thấy sản phẩm"
    }




# phân tích lỗi 
# Vì endpoint được khai báo là /products/product_id nên URL /products/1 không khớp và trả về 404 Not Found.
# Dòng khai báo sai là: @app.get("/products/product_id").
# /products/product_id không phải Path Parameter vì product_id không được đặt trong dấu {}.
# Endpoint đúng là: @app.get("/products/{product_id}")