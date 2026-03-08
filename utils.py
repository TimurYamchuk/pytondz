import math

def create_pagination_metadata(page: int, size: int, total_count: int, base_url: str):
    total_pages = math.ceil(total_count / size) if size > 0 else 0
    
    return {
        "total_items": total_count,
        "total_pages": total_pages,
        "current_page": page,
        "page_size": size,
        "next_page": f"{base_url}?page={page+1}&size={size}" if page < total_pages else None,
        "prev_page": f"{base_url}?page={page-1}&size={size}" if page > 1 else None
    }