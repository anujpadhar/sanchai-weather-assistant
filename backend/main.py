from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from agent import agent

app = FastAPI()

# 🔴 CORS MUST COME BEFORE ROUTES
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class UserQuery(BaseModel):
    message: str

@app.post("/chat")
def chat(query: UserQuery):
    response = agent.run(query.message)
    return {"response": response}
