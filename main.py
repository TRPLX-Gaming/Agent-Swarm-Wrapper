from fastapi import FastAPI, Request

app = FastAPI()

@app.get('/') 
def hi():
    return {'state': 'alive'}

@app.post('/gimme')
async def receive(request: Request):
    data = await request.json()
    print(data)
    return 'gotten'


