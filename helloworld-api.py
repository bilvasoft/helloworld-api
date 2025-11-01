from fastapi import FastAPI
app = FastAPI()
@app.get("/greeting")
async def root():
    return {"message": "Hello World"}