# Types de Mémoire pour Agents IA

## Vue d'ensemble

Ce document explique les différents types de mémoire implémentés dans le Module2.

## 1. Pas de mémoire (No Memory)

### Agent : `agent_no_memory.py`

```
Question 1: "Je m'appelle André"  →  Réponse 1
Question 2: "Mon nom ?"            →  Réponse 2 (ne se souvient pas)
```

**Avantages :**
- ⚡ Très rapide
- 💾 Aucune consommation mémoire
- 🎯 Simple et prévisible

**Inconvénients :**
- ❌ Pas de contexte
- ❌ Répète les mêmes questions

**Cas d'usage :** Questions indépendantes, calculatrice, traductions simples

---

## 2. Mémoire simple (Simple Variable)

### Agent : `agent_with_memory.py`

```
Input: "Je m'appelle André"
→ user_name = "André"  (stocké en variable)

Input: "Mon nom ?"
→ Check: user_name existe ?  →  "Tu t'appelles André"
```

**Avantages :**
- ⚡ Rapide
- 💾 Mémoire minimale
- 🎯 Précis pour 1 information

**Inconvénients :**
- ❌ Limite à 1 type d'info
- ❌ Pas de contexte conversationnel

**Cas d'usage :** Chatbot simple, formulaires, assistant personnel basique

---

## 3. Historique complet (Buffer Memory)

### Agent : `agent_with_historique.py`

```
Historique = [
    HumanMessage("Bonjour, je m'appelle André"),
    AIMessage("Enchanté André !"),
    HumanMessage("Quel est mon nom ?"),
    AIMessage("Vous vous appelez André")
]

Nouveau prompt = Historique[-10:] + Question actuelle
```

**Avantages :**
- ✅ Contexte complet
- ✅ Conversations naturelles
- ✅ Rappel de tout

**Inconvénients :**
- ⚠️ Consomme beaucoup de tokens
- ⚠️ Limite de taille (10 messages)
- ❌ Perdu à la fermeture

**Cas d'usage :** Sessions courtes, support client, tutoriel interactif

---

## 4. Mémoire résumée (Summarization Memory)

### Agent : `agent_summarization_memory.py`

```
Messages 1-6 :
[Humain: "...", AI: "...", ...] (6 messages)

↓ Résumé automatique après seuil

Résumé: "L'utilisateur développe un agent IA pour Ydays avec Ollama."

Messages 7-8 (récents):
[Humain: "Question récente", AI: "Réponse"]

Contexte final = Résumé + Messages récents (7-8)
```

**Fonctionnement :**
1. Stocke les messages normalement
2. Quand seuil atteint (6 messages) → Résume avec LLM
3. Garde résumé + 2 derniers messages
4. Répète le processus

**Avantages :**
- ✅ Économise les tokens
- ✅ Garde l'essentiel
- ✅ Conversations longues possibles
- ✅ Contexte + détails récents

**Inconvénients :**
- ⚠️ Perte d'informations mineures
- ⚠️ Coût du résumé (appel LLM)
- ❌ Perdu à la fermeture

**Cas d'usage :** Conversations longues, assistant projet, brainstorming

---

## 5. Vector Store (Mémoire sémantique)

### Agent : `agent_vector_store.py`

```
Input: "souviens-toi de André aime les agents d'IA"

↓ Embeddings (transformation en vecteur)

Vector: [0.234, -0.123, 0.567, ...]  →  ChromaDB

↓ Recherche sémantique

Query: "Qu'aime André ?"
→ Similarité vectorielle
→ Trouve: "André aime les agents d'IA" (95% similarité)
```

**Fonctionnement :**
1. Texte → Embeddings (vecteurs numériques)
2. Stockage dans ChromaDB (base vectorielle)
3. Recherche par similarité sémantique
4. Persiste sur disque

**Avantages :**
- ✅✅ Mémoire persistante (entre sessions)
- ✅✅ Recherche sémantique intelligente
- ✅✅ Pas de limite de taille
- ✅ Trouve même avec formulations différentes

**Inconvénients :**
- ⚠️⚠️ Plus lent (embeddings)
- ⚠️ Première exécution longue (téléchargement modèle)
- ⚠️ Nécessite ChromaDB

**Cas d'usage :** Base de connaissances, mémorisation long terme, FAQ intelligente

---

## Comparaison des performances

### Consommation de tokens (pour 20 échanges)

```
No Memory:           ~100 tokens/requête  (constant)
Simple Memory:       ~100 tokens/requête  (constant)
Buffer Memory:       ~2000 tokens/requête (croissant)
Summarization:       ~500 tokens/requête  (stable après résumé)
Vector Store:        ~200 tokens/requête  (seulement les résultats pertinents)
```

### Vitesse de réponse

```
No Memory:           ⚡⚡⚡ (0.5s)
Simple Memory:       ⚡⚡⚡ (0.5s)
Buffer Memory:       ⚡⚡  (1-2s selon historique)
Summarization:       ⚡⚡  (1-2s + résumé périodique)
Vector Store:        ⚡   (2-4s avec embeddings)
```

---

## Quand utiliser chaque type ?

### No Memory
- Calculatrice, traducteur
- API REST sans état
- Questions factuelles simples

### Simple Memory
- Chatbot avec prénom
- Formulaires conversationnels
- Assistant basique

### Buffer Memory (Historique)
- Support client (session)
- Tutoriel interactif
- Conversations courtes (<10 échanges)

### Summarization Memory
- Brainstorming long
- Gestion de projet
- Entretien d'embauche IA
- Conversations de 20+ échanges

### Vector Store
- Base de connaissances entreprise
- FAQ intelligente
- Assistant personnel long terme
- Système de recommandation

---

## Combinaisons possibles

On peut combiner plusieurs types :

```
Agent hybride = Buffer Memory (session) + Vector Store (long terme)
```

Exemple :
- Session actuelle → Buffer
- Faits importants → Vector Store
- Meilleur des deux mondes !

---

## Schéma récapitulatif

```
┌─────────────────────────────────────────────────────────┐
│                   TYPES DE MÉMOIRE                      │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  No Memory         Simple          Buffer              │
│  ┌─────┐          ┌─────┐         ┌──────────┐        │
│  │  ?  │          │name │         │ [...]    │        │
│  │  ?  │   →      │="X" │   →     │ [msg1]   │   →    │
│  │  ?  │          └─────┘         │ [msg2]   │        │
│  └─────┘                          │ [...]    │        │
│                                   └──────────┘         │
│                                                         │
│  Summarization                    Vector Store         │
│  ┌──────────┐                    ┌────────────┐       │
│  │ Résumé + │                    │ ChromaDB   │       │
│  │ [msg1-2] │   →                │ [vectors]  │       │
│  └──────────┘                    │ Persistent │       │
│                                  └────────────┘        │
└─────────────────────────────────────────────────────────┘
```

---

## Conclusion

Chaque type de mémoire a son utilité selon le cas d'usage. Le Module2 vous permet d'expérimenter avec tous ces types pour comprendre leurs forces et faiblesses !
