from fastapi import Body, FastAPI

app=FastAPI()

@app.get('/')
def root():
    return {"msg":"Welcome"}

@app.post('/Createuser')
def CreateUser(payload):
    print(payload)
    return {'msg':'Posted'}