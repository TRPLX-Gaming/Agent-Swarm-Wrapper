from pydantic import BaseModel
from contextlib import asynccontextmanager 
from fastapi import FastAPI, Request
# custom modules
from db.database import init_db, engine
from chat_engine import chat_swarm



@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield
    await engine.dispose()

app = FastAPI(lifespan=lifespan)

@app.get('/') 
def check():
    return {'state': 'alive'}

# for chatbot endpoint

class ChatRequest(BaseModel):
    message: str 

@app.post('/chat/completions')
async def chat(req: ChatRequest):
    user_msg = req.model_dump_json().strip()
    print(user_msg)

    result = await chat_swarm.execute_async(
        'Assistant',
        user_msg
    )

    # print(result)

    return {
        'message': result.final_output
    }
