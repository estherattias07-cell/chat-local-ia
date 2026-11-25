# Expérimentations avec le modèle local

Modèle utilisé : qwen3:0.6b, exécuté avec Ollama sur CPU.
Les observations reposent sur quelques essais et ne constituent
pas une évaluation générale du modèle.

## 1. Modification du message système

Question identique : « Explique ce qu’est une API. »

Avec la consigne initiale, le modèle a donné une définition
générale utilisant du vocabulaire technique.

Avec le rôle de professeur pour débutants, il a utilisé des mots
plus simples et ajouté un exemple d’achat et de livraison en ligne.

Cependant, l’exemple restait flou et la réponse comportait cinq
phrases, malgré la consigne de quatre phrases maximum.

Observation : le message système influence les réponses,
mais le modèle ne respecte pas toujours toutes les consignes.

## 2. Modification de la température

Question identique :
« Propose trois noms originaux pour un café où les clients
peuvent lire des livres. »

Les essais ont été effectués dans de nouvelles conversations,
avec le même modèle et le même message système.

À température 0,2 :
- Livre au café
- Boulevard du livre
- Café du livre

À température 1,2 :
- Sauter dans le livre
- Serenade des pages
- Livre en froid

À 0,2, les propositions étaient classiques et compréhensibles.
À 1,2, elles étaient plus inhabituelles, mais les explications
contenaient des phrases incohérentes.

Observation : dans ces essais, une température plus élevée
a augmenté l’originalité apparente, tout en diminuant la cohérence.
Il faudrait répéter les essais pour confirmer cette tendance.

## 3. Temps de réponse

Question : « Explique en deux phrases ce qu’est une API. »
Température : 0,2.

Temps mesuré manuellement : environ 9 secondes entre le clic
sur Envoyer et l’affichage de la réponse.

Cette mesure inclut les échanges HTTP, le traitement par le backend,
le chargement éventuel du modèle et la génération.
Elle ne mesure donc pas uniquement le temps de génération.

## 4. Conversation avec plusieurs échanges

Au début, j’ai donné trois informations :
- Mon chat s’appelle Pistache.
- Mon nombre préféré est 42.
- Mon projet s’appelle Nuage.

Après plusieurs questions sur d’autres sujets, j’ai demandé
de retrouver ces informations.

Le modèle a correctement retrouvé les trois éléments, mais
a ajouté une phrase inutile sur le café et le chat.

Observation : l’historique a permis de retrouver les informations
dans cette conversation. La limite de la fenêtre de contexte
n’a pas été atteinte ni mesurée.

## 5. Comparaison entre deux modèles

Cette expérience n’a pas été réalisée.

L’ordinateur disposait d’environ 8 Go de RAM au total,
avec très peu de mémoire disponible lors des vérifications.
J’ai conservé un seul modèle pour cette version du projet.

Le sélecteur affiche les modèles installés, mais son fonctionnement
avec un deuxième modèle reste à vérifier.

## Conclusion

Le comportement dépend du message système, des réglages
de génération et de l’historique transmis.

Une application peut fonctionner correctement même lorsque
le modèle donne une réponse incorrecte. Il faut donc distinguer
le fonctionnement du programme de la qualité du modèle.