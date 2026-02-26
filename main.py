from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI()

class NomePostRequest (BaseModel):
    nome: str
nomi= []

@app.post("/nome")
def post_nome(nomeReq: NomePostRequest):
    nomi.append(nomeReq.nome)

@app.get("/nome")
def get_nome():
    return nomi
    

