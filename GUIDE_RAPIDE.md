# Guide Rapide - Module 2

## Installation Rapide

```bash
cd Module2
pip install -r requirements.txt
```

## Quel agent choisir ?

### Besoin simple : `agent_no_memory.py`
```bash
python agent_no_memory.py
```
- Pas de mémoire
- Chaque question est indépendante
- Rapide et simple

### Mémoriser un prénom : `agent_with_memory.py`
```bash
python agent_with_memory.py
```
- Mémorise votre prénom
- Enrichit les questions avec votre nom

### Conversation contextuelle : `agent_with_historique.py`
```bash
python agent_with_historique.py
```
- Se souvient de toute la conversation
- Contexte maintenu
- Mémoire effacée à la fermeture

### Mémoire résumée : `agent_summarization_memory.py` 💡
```bash
python agent_summarization_memory.py
```
- Résume automatiquement l'historique
- Économise les tokens
- Garde le contexte important

### Stockage JSON : `agent_stockage_json.py` 💾
```bash
python agent_stockage_json.py
```
- Sauvegarde dans un fichier JSON
- Rechargement automatique au démarrage
- Format lisible et modifiable

### Mémoire persistante : `agent_vector_store.py` ⭐
```bash
python agent_vector_store.py
```
- Mémoire sauvegardée entre sessions
- Recherche sémantique intelligente
- Parfait pour mémoriser des faits

## Exemples d'utilisation du Vector Store

### Sauvegarder des informations
```
Vous : souviens-toi de André travaille chez Google
✓ Mémorisé : André travaille chez Google

Vous : souviens-toi de Mohamed aime Python
✓ Mémorisé : Mohamed aime Python
```

### Rechercher des informations
```
Vous : rappelle-moi où travaille André
📚 Mémoires trouvées (1) :
  1. André travaille chez Google
Agent : André travaille chez Google.
```

### Lister toutes les mémoires
```
Vous : list
📚 Toutes les mémoires (2) :
  1. André travaille chez Google
  2. Mohamed aime Python
```

### Recherche sémantique intelligente
```
# Fonctionne même avec des formulations différentes !
Vous : rappelle-moi le langage préféré de Mohamed
📚 Mémoires trouvées (1) :
  1. Mohamed aime Python
```

## Exemples d'utilisation de la Mémoire Résumée

### Conversation longue avec résumé
```
Vous : Je développe un agent d'IA pour Ydays
Agent : Super ! Comment puis-je t'aider ?

# ... plusieurs échanges ...

🔄 Résumé de la conversation en cours...
✓ Résumé mis à jour : L'utilisateur développe un agent IA pour Ydays...

Vous : summary
📝 Résumé : L'utilisateur développe un agent IA pour Ydays avec Ollama.

Vous : stats
📊 Statistiques :
   Messages en mémoire : 2
   Résumé actif : Oui
```

## Exemples d'utilisation du Stockage JSON

### Sauvegarder et recharger
```
# Première exécution
Vous : souviens-toi nom=André
✅ Mémorisé : nom = André

Vous : souviens-toi projet=Agent IA
✅ Mémorisé : projet = Agent IA

Vous : exit
💾 Mémoire sauvegardée dans 'memory.json'

# Deuxième exécution (redémarrage)
python agent_stockage_json.py

✅ Mémoire chargée depuis 'memory.json'
   Nombre d'informations : 2

Vous : rappelle nom
💡 nom = André

Vous : show
📚 CONTENU DE LA MÉMOIRE
🔑 Informations stockées :
   • nom: André
   • projet: Agent IA
```

## Comparaison Rapide

| Critère | no_memory | with_memory | with_historique | summarization | stockage_json | vector_store |
|---------|-----------|-------------|-----------------|---------------|---------------|--------------|
| Vitesse | ⚡⚡⚡ | ⚡⚡⚡ | ⚡⚡ | ⚡⚡ | ⚡⚡⚡ | ⚡ |
| Mémoire | ❌ | ✅ (1 info) | ✅✅ (session) | ✅✅ (résumée) | ✅✅ (structurée) | ✅✅✅ (sémantique) |
| Persistance | ❌ | ❌ | ❌ | ❌ | ✅ JSON | ✅ ChromaDB |
| Optimisation | N/A | N/A | ❌ | ✅ Tokens | ✅ Fichier | ✅ Recherche |
| Dépendances | 0 | 0 | LangChain | LangChain | 0 | LangChain + ChromaDB |

## Astuces

### Stockage JSON
- Fichier `memory.json` créé automatiquement
- Format JSON lisible - vous pouvez le modifier manuellement
- Sauvegarde automatique après chaque interaction
- Utilisez `export` pour voir le JSON brut
- Limité à 20 échanges dans l'historique

### Summarization Memory
- Résume automatiquement après 6 messages
- Combine résumé + messages récents pour le contexte
- Idéal pour les conversations longues
- Utilisez `stats` pour voir l'état de la mémoire

### Vector Store
- La première exécution est lente (téléchargement du modèle d'embeddings)
- Les mémoires sont dans `./chroma_db/` - ne supprimez pas ce dossier !
- Utilisez `clear` pour tout effacer

### Historique
- Limite de 10 derniers messages pour économiser les tokens
- Utilisez `history` pour voir la conversation complète

## Dépannage

### Erreur "No module named 'langchain'"
```bash
pip install -r requirements.txt
```

### ChromaDB lent au démarrage
C'est normal la première fois - il télécharge le modèle d'embeddings (~80MB)

### Ollama ne répond pas
```bash
ollama serve
ollama pull mistral
```

## Support

Pour les questions : consultez le README.md complet
