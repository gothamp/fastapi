"""FastAPI application with model and item endpoints."""

from enum import Enum
from pydantic import BaseModel
from fastapi import FastAPI


class ModelName(str, Enum):
    """Enumeration of supported model names."""
    alexnet = "alexnet"
    resnet = "resnet"
    lenet = "lenet"


app = FastAPI()


@app.get("/models/{model_name}")
async def get_model(model_name: ModelName):
    """Return a message based on the model name."""
    if model_name is ModelName.alexnet:
        return {"model_name": model_name, "message": "Deep Learning FTW!"}

    if model_name.value == "lenet":
        return {"model_name": model_name, "message": "LeCNN all the images"}

    return {"model_name": model_name, "message": "Have some residuals"}


fake_items_db = [{"item_name": "Foo"}, {"item_name": "Bar"}, {"item_name": "Baz"}]


@app.get("/items/")
async def read_item(skip: int = 0, limit: int = 10):
    """Return a list of items.

    Args:
        skip: Number of items to skip (default: 0)
        limit: Maximum number of items to return (default: 10)

    Returns:
        List of items from the database
    """
    return fake_items_db[skip : skip + limit]





class Item(BaseModel):
    """Item model with name, description, price, and optional tax."""

    name: str
    description: str | None = None
    price: float
    tax: float | None = None



@app.post("/items/")
async def create_item(item: Item):
    """Create a new item and return it with calculated price with tax if applicable."""
    item_dict = item.model_dump()
    if item.tax is not None:
        price_with_tax = item.price + item.tax
        item_dict.update({"price_with_tax": price_with_tax})
    return item_dict


@app.put("/items/{item_id}")
async def update_item(item_id: int, item: Item):
    return {"item_id": item_id, **item.model_dump()}
