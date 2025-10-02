# main.py
from fastapi import FastAPI
import asyncio

app = FastAPI()

# Simple async route
@app.get("/hello")
async def say_hello():
    return {"message": "Hello, FastAPI with async!"}

# Async route simulating a delay (e.g., external API call or DB query)
@app.get("/wait")
async def wait_example():
    await asyncio.sleep(3)  # non-blocking sleep
    return {"message": "Finished waiting for 3 seconds!"}

# Normal sync function (still works in FastAPI)
@app.get("/sync")
def sync_example():
    import time
    time.sleep(3)  # blocking sleep
    return {"message": "Finished waiting for 3 seconds (blocking)"}
