from fastapi import FastAPI
import uvicorn

app = FastAPI()

@app.get("/add")
def add(a, b):
    result=int(a)+int(b)
    return(f"Addition of {a}+{b} is : {result} ")

@app.get("/sub")
def sub(a,b):
    result=float(a)-float(b)
    return(f"Addition of {a}-{b} is : {result} ")


if __name__=="__main__":
    uvicorn.run(app, host="0.0.0.0", port=9321)