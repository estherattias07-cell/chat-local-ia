# Ce que j’ai appris

## LLM, modèle et Ollama

Un LLM est un modèle d’IA entraîné sur de nombreux textes.
Il génère une réponse progressivement, en prédisant les tokens
qui peuvent suivre à partir du contexte.

Le modèle contient notamment les paramètres appris pendant
l’entraînement. Ollama est le logiciel qui permet de télécharger
et d’exécuter ce modèle.

Dans mon projet, Ollama exécute Qwen3 0.6B.

## Tokens et paramètres

Un token est un morceau de texte : un mot, une partie de mot
ou un signe de ponctuation, par exemple.

Les paramètres sont des valeurs numériques apprises pendant
l’entraînement. Ils participent aux calculs du modèle.
1B signifie environ un milliard de paramètres.

Le nombre de paramètres influence les ressources nécessaires,
mais ne suffit pas à déterminer la qualité d’un modèle.

## Exécution locale et API distante

En local, les calculs sont réalisés sur mon ordinateur.
Une fois le modèle téléchargé et les outils installés,
la génération peut fonctionner sans Internet.

Avec une API distante, mon programme envoie une demande
à un serveur qui exécute le modèle.

Une API peut aussi être locale : c’est le cas de l’API HTTP
d’Ollama utilisée dans mon projet.

## CPU, GPU et mémoire

Le CPU effectue les calculs généraux.
Un GPU peut accélérer les calculs du modèle grâce à son
traitement en parallèle.

La RAM contient les données nécessaires pendant l’exécution.
La VRAM est la mémoire du GPU.

La quantification représente certaines valeurs du modèle avec
moins de bits. Elle réduit la mémoire nécessaire, mais peut
modifier la qualité des réponses.

## Prompt, message système et contexte

Le prompt est la demande ou le contenu fourni au modèle.

Le message système donne des consignes générales,
comme « Réponds en français » ou « Tu es un professeur ».

Les rôles utilisés sont :
- system : les consignes générales ;
- user : les messages de l’utilisateur ;
- assistant : les réponses du modèle.

La fenêtre de contexte est la quantité limitée de tokens
que le modèle peut prendre en compte à un moment donné.

Dans mon application, React renvoie l’historique à chaque demande.
Le modèle utilise cet historique pour suivre la conversation.
Cela ne modifie pas ses paramètres et ne l’entraîne pas.

## Température et hallucinations

La température influence le choix des prochains tokens.
Une température basse favorise des choix plus prévisibles.
Une température élevée favorise davantage de variété.

Une température élevée ne garantit pas une meilleure réponse.
Une température basse ne garantit pas une réponse exacte.

Une hallucination est une information inventée ou incorrecte
présentée par le modèle comme une réponse plausible.

## HTTP, API et JSON

Une API définit comment un programme peut communiquer
avec un autre.

HTTP permet d’envoyer des requêtes et de recevoir des réponses.
Dans mon application :
- GET /models récupère la liste des modèles ;
- POST /chat envoie une conversation.

JSON est un format textuel structuré utilisé pour échanger
les données, par exemple le modèle choisi et les messages.

## Rôle des différentes parties

React affiche l’interface et conserve les messages pendant
la conversation.

FastAPI crée le backend Python qui reçoit les demandes.
Pydantic vérifie le format des données reçues.
HTTPX permet au backend d’appeler l’API d’Ollama.
Uvicorn fait fonctionner le serveur FastAPI.

Ollama exécute le modèle et renvoie sa réponse.

CORS permet au navigateur de vérifier que le backend autorise
les appels provenant de l’adresse du frontend.
Ce mécanisme ne remplace pas une authentification.

## Cheminement complet d’un message

1. Je saisis un message dans React.
2. React l’ajoute à l’historique.
3. React envoie la conversation à FastAPI en JSON.
4. FastAPI vérifie les données.
5. FastAPI transmet la demande et la température à Ollama.
6. Ollama fait générer une réponse par le modèle.
7. FastAPI récupère le texte et le renvoie à React.
8. React affiche la réponse et l’ajoute à l’historique.

## Mes choix techniques

J’ai utilisé React pour construire une interface interactive.

J’ai utilisé FastAPI pour créer une API en Python.
Le frontend communique avec ce backend, qui appelle Ollama.

L’historique reste en mémoire dans le frontend pour cette
première version, sans base de données.

J’utilise stream: false pour recevoir la réponse complète
avant de l’afficher.

J’ai conservé un petit modèle compte tenu de la mémoire
disponible sur mon ordinateur.