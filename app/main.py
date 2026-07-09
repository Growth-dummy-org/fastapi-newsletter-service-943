from fastapi import FastAPI

from . import store
from .models import Newsletter

# build variant 2
app = FastAPI(title="Newsletter service", version="0.1.2")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/newsletters")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/newsletters")
def create(item: Newsletter):
    store.add(item.name)
    return item
