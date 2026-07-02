from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel, field_validator
from collections.abc import Callable
products_db:list[dict[str , str | int |float ]] = [
    {"id": 101, "name": "Bàn phím cơ", "stock": 5, "price": 1200000.0},
    {"id": 102, "name": "Chuột Gaming", "stock": 2, "price": 600000.0}
]

class Order(BaseModel):
    id_order: int 
    quantity_buy: int 
    @field_validator('quantity_buy')
    def check_the_quantity(cls, v:int):
        if v < 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Số lượng mua phải lớn hơn 0"
            )
        return v
        

orders_db = []
find_the_order:Callable[[list[dict[str, str |int|float]], int], dict[str, str |int | float] | None] = lambda the_list, the_order_id: next((order for order in the_list if order["id"] == the_order_id), None)

app = FastAPI()
@app.post("/orders", tags= ["Thêm vào order"], status_code=status.HTTP_201_CREATED)
async def add_new_order(add_order:Order) -> dict[str, str]:
    the_new_order = find_the_order(products_db, add_order.id_order)
    if the_new_order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không có mã sản phẩm trong kho"
        )
    if int(the_new_order["stock"]) < add_order.quantity_buy:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Sản phẩm không đủ số lượng trong kho"
        )
    the_new_order["stock"] = int(the_new_order["stock"]) -  add_order.quantity_buy
    return {
        "message": "Đã thêm phần tử thành công !"
    }
""" 
    PHẦN 1: BÁO CÁO PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP
    INPUT: CÓ PRODUCT_ID VÀ QUANTITY 
    OUTPUT KHI THÀNH CÔNG SẼ TRẢ VỀ STATUS CODE 201 VÀ THÔNG BÁO CHO NGƯỜI DÙNG
    OUTPUT KHI THẤT BẠI SẼ TRẢ VỀ THÔNG BÁO LỖI PHÙ HỢP VỚI NGƯỜI DÙNG
    KHI TRUYỀN INPUT VÀO
    THIẾT KẾ CÁC BƯỚC XỬ LÝ
    + NHẬP ID CỦA PRODUCT VÀ QUANTTY

    -> NẾU SỐ LƯỢNG ẤM => THÔNG BÁO SỐ LƯỢNG MUA PHẢI LỚN HƠN 0
    
    -> NẾU ĐẶT SỐ LƯỢNG ĐẠT LỚN HƠN SO VỚI TỒN KHO -> THÔNG BÁO LỖI 400 VỚI SỐ LƯỢNG KHO LỚN VỚI CHO PHÉP
    
    -> NẾU ĐẠT TIÊU CHUẨN THÌ SẼ TRỪ BỚT SỐ LƯỢNG KHO VÀ THÊM VÀO ORDER_DB CŨNG NHƯ TRẢ VỀ 201
    
    CODE 
"""

