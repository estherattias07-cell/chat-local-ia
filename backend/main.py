from typing import Literal

import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

OLLAMA_URL = "http://localhost:11434"


class Message(BaseModel):
    role: Literal["system", "user", "assistant"]
    content: str = Field(min_length=1)


class DemandeChat(BaseModel):
    model: str = Field(min_length=1)
    messages: list[Message] = Field(min_length=1)
    temperature: float = Field(default=0.2, ge=0, le=2)


@app.get("/")
def accueil():
    return {"message": "Le backend fonctionne !"}


@app.get("/models")
async def liste_modeles():
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            reponse = await client.get(
                f"{OLLAMA_URL}/api/tags"
            )
            reponse.raise_for_status()

        return reponse.json()

    except httpx.HTTPError:
        raise HTTPException(
            status_code=503,
            detail="Impossible de récupérer les modèles. Vérifie Ollama."
        )


@app.post("/chat")
async def discuter(demande: DemandeChat):
    donnees = {
        "model": demande.model,
        "messages": [
            message.model_dump()
            for message in demande.messages
        ],
                "stream": False,
        "options": {
            "temperature": demande.temperature
        }
    }

    try:
        async with httpx.AsyncClient(timeout=180) as client:
            reponse = await client.post(
                f"{OLLAMA_URL}/api/chat",
                json=donnees
            )
            reponse.raise_for_status()

        resultat = reponse.json()

        return {
            "role": "assistant",
            "content": resultat["message"]["content"]
        }

    except httpx.TimeoutException:
        raise HTTPException(
            status_code=504,
            detail="Le modèle a mis trop de temps à répondre."
        )

    except httpx.HTTPStatusError:
        raise HTTPException(
            status_code=502,
            detail="Ollama a refusé la demande. Vérifie le modèle choisi."
        )

    except httpx.RequestError:
        raise HTTPException(
            status_code=503,
            detail="Ollama est inaccessible. Vérifie qu’il est ouvert."
        )