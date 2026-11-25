# Mon chat local

Application web permettant de discuter avec un modèle d’IA exécuté localement avec Ollama.

## Technologies

- Frontend : React, TypeScript et Vite.
- Backend : Python et FastAPI.
- Communication avec Ollama : HTTPX.
- Modèle testé : qwen3:0.6b.
- Aucune authentification ni base de données.

## Fonctionnalités

- Envoyer des messages et afficher les réponses.
- Conserver l’historique pendant la conversation.
- Démarrer une nouvelle conversation.
- Sélectionner un modèle parmi ceux installés.
- Afficher un indicateur pendant la génération.

L’historique est conservé dans la mémoire du frontend.
Il disparaît au rechargement de la page.

## Prérequis

Versions utilisées pendant le développement :

- Windows.
- Python 3.14.10.
- Node.js 24.21.0 et npm.
- Ollama installé et démarré.

L’application a été testée sur un ordinateur disposant d’environ
8 Go de RAM, avec génération sur CPU. La mémoire disponible étant
limitée, seul qwen3:0.6b a été testé.

Les besoins matériels dépendent du modèle choisi et de la longueur
du contexte. Cette configuration ne constitue pas un minimum garanti.

## Installer le modèle

```powershell
ollama pull qwen3:0.6b
```

Pour afficher les modèles installés :

```powershell
ollama list
```

## Installer et démarrer le backend

Depuis le dossier du projet :

```powershell
cd backend
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn main:app --reload
```

Laisser ce terminal ouvert.

Backend : http://localhost:8000
Documentation interactive : http://localhost:8000/docs

## Installer et démarrer le frontend

Dans un deuxième terminal, depuis le dossier du projet :

```powershell
cd frontend
npm install
npm run dev
```

Laisser ce terminal ouvert et ouvrir :

http://localhost:5173

Le backend autorise cette adresse pour les appels depuis le navigateur.
Si Vite utilise un autre port, il faut adapter la configuration CORS
dans backend/main.py.

## Cheminement d’un message

1. L’utilisateur écrit un message dans React.
2. React envoie le modèle choisi, le message système et l’historique
   à FastAPI avec une requête HTTP POST /chat.
3. FastAPI vérifie le format des données et les transmet à Ollama.
4. Ollama exécute le modèle local, qui génère une réponse.
5. FastAPI renvoie le texte à React.
6. React affiche la réponse et l’ajoute à l’historique.

Le frontend appelle uniquement FastAPI.
C’est le backend qui communique avec Ollama.

## Vérification du frontend

```powershell
cd frontend
npm run build
```

## Problème de certificat npm rencontré sous Windows

En cas d’erreur UNABLE_TO_GET_ISSUER_CERT_LOCALLY,
le réglage suivant a résolu le problème sur le poste utilisé :

```powershell
$env:NODE_USE_SYSTEM_CA = "1"
npm install
```

Ce réglage utilise les certificats reconnus par Windows.
Il s’applique au terminal courant.

## Limites observées

- Le petit modèle peut produire des réponses incorrectes ou incohérentes.
- Le respect du message système n’est pas garanti.
- Le sélecteur est implémenté, mais le changement entre deux modèles
  n’a pas été testé.
- L’historique n’est pas sauvegardé sur disque.
- Le backend attend au maximum 180 secondes pour une réponse d’Ollama.