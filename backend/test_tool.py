import asyncio
import json

import httpx


def additionner(a: int, b: int) -> int:
    return a + b


async def tester():
    outils = [
        {
            "type": "function",
            "function": {
                "name": "additionner",
                "description": "Calculer la somme de deux nombres entiers.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "a": {"type": "integer"},
                        "b": {"type": "integer"}
                    },
                    "required": ["a", "b"]
                }
            }
        }
    ]

    messages = [
        {
            "role": "user",
            "content": (
                "Utilise l’outil additionner pour calculer 17 + 25. "
                "Réponds ensuite en français."
            )
        }
    ]

    async with httpx.AsyncClient(timeout=180) as client:
        print("1. Envoi de la demande à Qwen…")

        reponse = await client.post(
            "http://localhost:11434/api/chat",
            json={
                "model": "qwen3:0.6b",
                "messages": messages,
                "tools": outils,
                "stream": False
            }
        )
        reponse.raise_for_status()

        message = reponse.json()["message"]
        appels = message.get("tool_calls", [])

        if not appels:
            print("Aucun appel d’outil reçu. Voici la réponse :")
            print(message.get("content", ""))
            return

        messages.append(message)

        for appel in appels:
            fonction = appel["function"]
            nom = fonction["name"]
            arguments = fonction.get("arguments", {})

            if nom != "additionner":
                raise ValueError(f"Outil inconnu : {nom}")

            a = arguments.get("a")
            b = arguments.get("b")

            if type(a) is not int or type(b) is not int:
                raise ValueError("Les arguments doivent être des entiers.")

            print(f"2. Python exécute additionner({a}, {b})")
            resultat = additionner(a, b)
            print("3. Résultat du calcul :", resultat)

            messages.append({
                "role": "tool",
                "tool_name": nom,
                "tool_call_id": appel["id"],
                "content": json.dumps({"resultat": resultat})
            })

        print("4. Envoi du résultat à Qwen…")

        reponse_finale = await client.post(
            "http://localhost:11434/api/chat",
            json={
                "model": "qwen3:0.6b",
                "messages": messages,
                "stream": False
            }
        )
        reponse_finale.raise_for_status()

        texte = reponse_finale.json()["message"]["content"]
        print("5. Réponse de Qwen :", texte)


asyncio.run(tester())