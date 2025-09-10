from  fastapi import FastAPI,Path

app = FastAPI()

inventory = {
    1:{
        "name":"Milk",
        "price":3.99,
        "brand":"Aavin"
    }
}

@app.get("/get-item/{item_id}")
def item(item_id: int):
    return inventory[item_id+1]
