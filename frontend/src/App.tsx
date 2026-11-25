import { useEffect, useRef, useState } from 'react'
import type { FormEvent } from 'react'
import './App.css'

type Message = {
  role: 'user' | 'assistant'
  content: string
}

type Modele = {
  name: string
}

const API = 'http://localhost:8000'

export default function App() {
  const [modeles, setModeles] = useState<Modele[]>([])
  const [modele, setModele] = useState('')
  const [messages, setMessages] = useState<Message[]>([])
  const [texte, setTexte] = useState('')
  const [chargement, setChargement] = useState(false)
  const [erreur, setErreur] = useState('')
  const finConversation = useRef<HTMLDivElement>(null)

  useEffect(() => {
    const controleur = new AbortController()

    async function chargerModeles() {
      try {
        const reponse = await fetch(`${API}/models`, {
          signal: controleur.signal,
        })

        if (!reponse.ok) {
          throw new Error('Impossible de récupérer les modèles.')
        }

        const donnees = await reponse.json()
        const liste: Modele[] = donnees.models

        setModeles(liste)
        setModele(liste[0]?.name ?? '')

        if (liste.length === 0) {
          setErreur('Aucun modèle installé dans Ollama.')
        }
      } catch {
        if (!controleur.signal.aborted) {
          setErreur('Vérifie que le backend et Ollama sont démarrés.')
        }
      }
    }

    void chargerModeles()

    return () => controleur.abort()
  }, [])

  useEffect(() => {
    finConversation.current?.scrollIntoView({
      behavior: 'smooth',
    })
  }, [messages, chargement])

  function nouvelleConversation() {
    setMessages([])
    setTexte('')
    setErreur('')
  }

  async function envoyer(event: FormEvent<HTMLFormElement>) {
    event.preventDefault()

    if (!texte.trim() || !modele || chargement) return

    const question = texte.trim()
    const historique: Message[] = [
      ...messages,
      { role: 'user', content: question },
    ]

    setMessages(historique)
    setTexte('')
    setErreur('')
    setChargement(true)

    try {
      const reponse = await fetch(`${API}/chat`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          model: modele,
          messages: [
            {
              role: 'system',
              content:
                'Tu es un professeur patient pour une personne débutante. ' +
                'Réponds en français avec des mots simples, en quatre phrases maximum. ' +
                'Utilise un exemple concret de la vie quotidienne. ' +
                'Si tu ne sais pas, dis-le.',
            },
            ...historique,
          ],
        }),
      })

      const donnees = await reponse.json()

      if (!reponse.ok) {
        throw new Error(
          typeof donnees.detail === 'string'
            ? donnees.detail
            : 'Impossible de recevoir la réponse.',
        )
      }

      if (typeof donnees.content !== 'string') {
        throw new Error('La réponse reçue est incorrecte.')
      }

      setMessages([
        ...historique,
        { role: 'assistant', content: donnees.content },
      ])
    } catch (error) {
      setMessages(historique.slice(0, -1))
      setTexte(question)
      setErreur(
        error instanceof Error
          ? error.message
          : 'Une erreur est survenue.',
      )
    } finally {
      setChargement(false)
    }
  }

  return (
    <main className="chat">
      <header className="chat-header">
        <h1>Mon chat local</h1>

        <button
          type="button"
          className="button-secondary"
          onClick={nouvelleConversation}
          disabled={chargement}
        >
          + Nouvelle conversation
        </button>
      </header>

      <div className="model-picker">
        <label htmlFor="modele">Modèle</label>

        <select
          id="modele"
          value={modele}
          disabled={chargement || modeles.length === 0}
          onChange={(event) => {
            setModele(event.target.value)
            nouvelleConversation()
          }}
        >
          {modeles.length === 0 && (
            <option value="">Aucun modèle disponible</option>
          )}

          {modeles.map((item) => (
            <option key={item.name} value={item.name}>
              {item.name}
            </option>
          ))}
        </select>
      </div>

      <section
        className="conversation"
        aria-label="Conversation"
        aria-busy={chargement}
      >
        {messages.length === 0 && (
          <div className="empty-state">
            <h2>De quoi veux-tu parler ?</h2>
            <p>Écris ton premier message ci-dessous.</p>
          </div>
        )}

        {messages.map((message, index) => (
          <article
            key={index}
            className={`message message-${message.role}`}
          >
            <strong>
              {message.role === 'user' ? 'Toi' : 'Assistant'}
            </strong>
            <p>{message.content}</p>
          </article>
        ))}

        {chargement && (
          <p className="loading" role="status">
            Le modèle prépare sa réponse…
          </p>
        )}

        <div ref={finConversation} />
      </section>

      {erreur && (
        <p className="error" role="alert">
          {erreur}
        </p>
      )}

      <form className="composer" onSubmit={envoyer}>
        <label className="sr-only" htmlFor="message">
          Ton message
        </label>

        <textarea
          id="message"
          value={texte}
          onChange={(event) => setTexte(event.target.value)}
          placeholder="Écris ton message…"
          rows={3}
          disabled={chargement}
        />

        <button
          type="submit"
          disabled={chargement || !texte.trim() || !modele}
        >
          {chargement ? 'En cours…' : 'Envoyer'}
        </button>
      </form>
    </main>
  )
}