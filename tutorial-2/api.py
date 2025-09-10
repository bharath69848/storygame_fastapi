from fastapi import FastAPI

app = FastAPI(title = "Chennai Api server")

catalog = {
    "tomatoes":{
        "units":"boxes",
        "qty":1000
    },
    "Onions":{
        "units":"boxes",
        "qty":10000
    }
}

@app.get("/warehouse/{product}")
async def load_truck(product,order_qty):
    return {
        "product":product,
        "order_qty":order_qty,
        "units":catalog[product]["units"]
    }