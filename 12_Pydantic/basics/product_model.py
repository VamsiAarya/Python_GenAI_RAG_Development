from pydantic import BaseModel
from typing import List, Optional,Dict

class Product(BaseModel):
    id: int
    name: str
    price: float
    image_urls: List[str]
    blogs: Optional[str] = None
    others: Dict[str, int] = {}

# example usage of pydantic model & type hints from typing module

product_data = {
    "id": 1,
    "name": "Example Product",
    "price": 19.99,
    "image_urls": ["https://example.com/image1.jpg", "https://example.com/image2.jpg"],
    "blogs": "https://example.com/blog-post",
    "others": {"weight": 100, "dimensions": 50}
}

product = Product(**product_data)
print(product)

#List, Optional, Dict are imported from typing module to provide type hints for the fields in the Product model.
#str, int, float are built-in types in Python and are used to specify the expected data types for the fields in the Product model.
#both are used to define the structure and data types of the Product model, allowing for validation and type checking when creating instances of the model..
