from fastapi import FastAPI, Query
from typing import Annotated


app = FastAPI()

items = ["item1", "item2", "item3", "item4", "item5", "item6", "item7", "item8", "item9", "item10"]

@app.get("/items")
def read_items(skip: int = 0, limit: Annotated[int, Query(ge=1, le=10)] = 10):
    return items[skip: skip+limit]
