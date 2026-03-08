from fastapi import FastAPI, Query
from schemas import PaginatedResponse, Product
import database

app = FastAPI()

# Ініціалізація бази при старті
database.init_db()

@app.get("/products", response_model=PaginatedResponse[Product])
async def read_products(page: int = Query(1, ge=1), size: int = Query(10, ge=1)):
    items, total = database.get_products(page, size)
    total_pages = (total + size - 1) // size
    
    return {
        "items": items,
        "pagination": {
            "total_items": total,
            "total_pages": total_pages,
            "current_page": page,
            "page_size": size,
            "next_page": f"/products?page={page+1}&size={size}" if page < total_pages else None,
            "prev_page": f"/products?page={page-1}&size={size}" if page > 1 else None
        }
    }