# Module 2 - Agents avec Mémoire

Ce module contient six types d'agents IA avec différents niveaux de mémoire et méthodes de stockage.

## Fichiers

### 1. agent_no_memory.py
Agent réactif simple sans mémoire. Chaque question est traitée indépendamment.

**Utilisation :**
```bash
python agent_no_memory.py
```

### 2. agent_with_memory.py
Agent avec mémoire simple du prénom de l'utilisateur via une variable Python.

**Fonctionnalités :**
- Mémorise votre prénom quand vous dites "je m'appelle [prénom]"
- Se rappelle de votre nom quand vous demandez "mon nom"
- Enrichit les requêtes à Ollama avec votre prénom

**Utilisation :**
```bash
python agent_with_memory.py
```

**Exemple :**
```
Vous : je m'appelle Mohamed
Enchanté Mohamed !

Vous : mon nom
Tu t'appelles Mohamed.

Vous : quelle est la capitale de la France ?
Agent : La capitale de la France est Paris.
```

### 3. agent_with_historique.py
Agent avec historique complet de conversation utilisant LangChain.

**Fonctionnalités :**
- Mémoire complète de toute la conversation
- Contexte maintenu entre les questions
- Commandes : `history`, `clear`, `exit`, `quit`

**Utilisation :**
```bash
# Installation des dépendances
pip install -r requirements.txt

# Lancement de l'agent
python agent_with_historique.py
```

**Exemple :**
```
Vous : Bonjour, je m'appelle André
Agent : Enchanté André ! Comment puis-je vous aider ?

Vous : Quel est mon nom ?
Agent : Vous vous appelez André.

Vous : history
--- Historique de conversation ---
Human: Bonjour, je m'appelle André
AI: Enchanté André ! Comment puis-je vous aider ?
Human: Quel est mon nom ?
AI: Vous vous appelez André.
```

### 4. agent_summarization_memory.py
Agent avec mémoire résumée (Summarization Memory).

**Fonctionnalités :**
- **Résumé automatique** : Résume l'historique après 6 messages pour économiser la mémoire
- **Contexte maintenu** : Garde les informations importantes dans le résumé
- **Optimisation tokens** : Réduit la consommation de tokens du LLM
- Commandes : `summary`, `history`, `stats`, `clear`, `exit`

**Utilisation :**
```bash
# Installation des dépendances
pip install -r requirements.txt

# Lancement de l'agent
python agent_summarization_memory.py
```

**Exemple :**
```
Vous : Je développe un agent d'IA pour Ydays
Agent : C'est super ! Un projet d'agent IA pour Ydays...

Vous : Mon projet utilise Ollama et Python
Agent : Excellent choix ! Ollama permet d'avoir un LLM local...

# ... plusieurs échanges ...

🔄 Résumé de la conversation en cours...
✓ Résumé mis à jour : L'utilisateur développe un agent IA pour Ydays...

Vous : summary
📝 Résumé de la conversation :
   L'utilisateur développe un agent IA pour Ydays avec Ollama et Python.

Vous : Rappelle-moi de mon projet
Agent : Tu travailles sur un agent d'IA pour Ydays, en utilisant Ollama et Python.
```

### 5. agent_stockage_json.py
Agent avec stockage JSON persistant (fichier local).

**Fonctionnalités :**
- **Sauvegarde automatique** : Tous les échanges sont sauvegardés dans memory.json
- **Rechargement automatique** : La mémoire est restaurée au démarrage
- **Stockage structuré** : Informations clé-valeur + historique de conversation
- **Export/Import** : Format JSON lisible et modifiable
- Commandes : `souviens-toi`, `rappelle`, `show`, `export`, `save`, `clear`, `exit`

**Utilisation :**
```bash
# Aucune dépendance supplémentaire nécessaire
python agent_stockage_json.py
```

**Exemple :**
```
Vous : souviens-toi nom=André
✅ Mémorisé : nom = André
💾 Mémoire sauvegardée dans 'memory.json'

Vous : souviens-toi projet=Agent d'IA
✅ Mémorisé : projet = Agent d'IA
💾 Mémoire sauvegardée dans 'memory.json'

Vous : show
📚 CONTENU DE LA MÉMOIRE
🔑 Informations stockées :
   • nom: André
   • projet: Agent d'IA

Vous : exit
💾 Mémoire sauvegardée dans 'memory.json'
👋 Au revoir !

# Relancer le script
python agent_stockage_json.py

✅ Mémoire chargée depuis 'memory.json'
   Dernière sauvegarde : 2025-11-01 22:20:45
   Nombre d'informations : 2

Vous : rappelle nom
💡 nom = André
```

**Contenu de memory.json :**
```json
{
  "memories": {
    "nom": "André",
    "projet": "Agent d'IA"
  },
  "conversation_history": [...],
  "last_saved": "2025-11-01 22:20:45"
}
```

### 6. agent_vector_store.py
Agent avec mémoire persistante utilisant un Vector Store (ChromaDB).

**Fonctionnalités :**
- **Mémoire persistante** : Les informations sont sauvegardées entre les sessions
- **Recherche sémantique** : Trouve les informations même avec des formulations différentes
- **Embeddings locaux** : Utilise sentence-transformers (pas besoin d'API)
- Commandes : `souviens-toi de`, `rappelle-moi`, `list`, `clear`, `exit`

**Utilisation :**
```bash
# Installation des dépendances
pip install -r requirements.txt

# Lancement de l'agent
python agent_vector_store.py
```

**Exemple :**
```
Vous : souviens-toi de André aime les agents d'IA
✓ Mémorisé : André aime les agents d'IA

Vous : souviens-toi de Mohamed préfère Python à JavaScript
✓ Mémorisé : Mohamed préfère Python à JavaScript

Vous : rappelle-moi ce qu'aime André
📚 Mémoires trouvées (1) :
  1. André aime les agents d'IA
Agent : André aime les agents d'IA.

Vous : list
📚 Toutes les mémoires (2) :
  1. André aime les agents d'IA
  2. Mohamed préfère Python à JavaScript

# Les mémoires sont persistantes - relancez le script et elles seront toujours là !
```

## Installation

### Prérequis
- Python 3.11+
- Ollama installé et modèle Mistral téléchargé

### Installation d'Ollama
```bash
# Télécharger le modèle Mistral
ollama pull mistral

# Tester
ollama run mistral "Bonjour !"
```

### Installation des dépendances Python
```bash
# Pour agent_no_memory.py et agent_with_memory.py (aucune dépendance)
# Pas besoin d'installation

# Pour agent_with_historique.py
pip install -r requirements.txt
```

## Architecture

```
Module2/
├── agent_no_memory.py              # Agent sans mémoire
├── agent_with_memory.py            # Agent avec mémoire simple
├── agent_with_historique.py        # Agent avec historique LangChain
├── agent_summarization_memory.py   # Agent avec mémoire résumée
├── agent_stockage_json.py          # Agent avec stockage JSON
├── agent_vector_store.py           # Agent avec mémoire persistante
├── memory.json                     # Fichier de stockage JSON (créé automatiquement)
├── memory.example.json             # Exemple de fichier memory.json
├── chroma_db/                      # Base de données ChromaDB (créée automatiquement)
├── requirements.txt                # Dépendances
├── README.md                       # Documentation
├── GUIDE_RAPIDE.md                 # Guide rapide
└── TYPES_DE_MEMOIRE.md             # Explications théoriques
```

## Comparaison des agents

| Agent | Mémoire | Persistance | Format | Optimisation | Dépendances | Complexité |
|-------|---------|-------------|--------|--------------|-------------|------------|
| agent_no_memory | ❌ Aucune | ❌ Non | N/A | N/A | Aucune | Faible |
| agent_with_memory | ✅ Prénom | ❌ Non | Variable | N/A | Aucune | Moyenne |
| agent_with_historique | ✅✅ Complète | ❌ Non | RAM | ❌ Non | LangChain | Élevée |
| agent_summarization_memory | ✅✅ Résumée | ❌ Non | RAM | ✅ Tokens | LangChain | Élevée |
| agent_stockage_json | ✅✅ Structurée | ✅ Oui | JSON | ✅ Fichier | Aucune | Moyenne |
| agent_vector_store | ✅✅✅ Sémantique | ✅ Oui | ChromaDB | ✅ Recherche | LangChain + ChromaDB | Très élevée |

## Technologies

- **Python 3.11+**
- **Ollama** (LLM local - Mistral)
- **LangChain** (pour l'historique et les agents)
- **ChromaDB** (vector store pour la mémoire persistante)
- **Sentence-Transformers** (embeddings locaux pour la recherche sémantique)
- **HuggingFace** (modèles d'embeddings)

## Auteur

Boukhatem M – Ydays 2025

## Notes

- Tous les agents gèrent correctement l'encodage UTF-8 sur Windows
- L'agent avec historique nécessite plus de ressources (LangChain)
- Pour une utilisation en production, considérez l'utilisation de bases de données pour la persistance
