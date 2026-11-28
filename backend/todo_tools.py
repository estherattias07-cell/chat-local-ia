import os

import httpx
from fastapi import HTTPException


TODO_API_URL = os.getenv(
    "TODO_API_URL",
    "http://localhost:3000"
).rstrip("/")


async def appeler_todo(
    methode: str,
    chemin: str,
    jeton: str,
    donnees: dict | None = None
):
    try:
        async with httpx.AsyncClient(timeout=20) as client:
            reponse = await client.request(
                methode,
                f"{TODO_API_URL}{chemin}",
                headers={"Authorization": f"Bearer {jeton}"},
                json=donnees
            )

    except httpx.RequestError:
        raise HTTPException(
            status_code=503,
            detail="Impossible de contacter le backend Todo."
        )

    if reponse.status_code == 401:
        raise HTTPException(
            status_code=401,
            detail="Reconnecte-toi à ton application Todo."
        )

    if reponse.status_code == 403:
        raise HTTPException(
            status_code=403,
            detail="Tu n’as pas accès à cette action."
        )

    if not reponse.is_success:
        raise HTTPException(
            status_code=502,
            detail=(
                "Le backend Todo a refusé l’action "
                f"(code {reponse.status_code})."
            )
        )

    if reponse.status_code == 204:
        return None

    return reponse.json()


async def lister_taches(jeton: str):
    return await appeler_todo("GET", "/todos", jeton)


async def creer_tache(
    jeton: str,
    title: str,
    description: str = ""
):
    return await appeler_todo(
        "POST",
        "/todos",
        jeton,
        {
            "title": title,
            "description": description
        }
    )


async def modifier_tache(
    jeton: str,
    id: int,
    changements: dict
):
    return await appeler_todo(
        "PATCH",
        f"/todos/{id}",
        jeton,
        changements
    )


async def supprimer_tache(jeton: str, id: int):
    await appeler_todo("DELETE", f"/todos/{id}", jeton)

    return {
        "id": id,
        "supprimee": True
    }