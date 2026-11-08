import utils.session
from fastapi import FastAPI


app = FastAPI()

@app.get("/")
def view():
    return "Hello, World!"