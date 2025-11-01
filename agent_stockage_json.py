import sys
import os
import json
from datetime import datetime

# Configure l'encodage UTF-8 pour la console Windows
if sys.platform == "win32":
    os.system("chcp 65001 >nul")
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    sys.stdin.reconfigure(encoding='utf-8')

import subprocess

# Fichier de stockage de la mémoire
MEMORY_FILE = "memory.json"

def reactive_agent(prompt):
    """Envoie une requête à Ollama et retourne la réponse."""
    r = subprocess.run(
        ["ollama", "run", "mistral", prompt],
        capture_output=True,
        text=True,
        encoding='utf-8',
        errors='replace'
    )
    return r.stdout.strip()

def load_memory():
    """
    Charge la mémoire depuis le fichier JSON.

    Returns:
        dict: Données de mémoire ou dictionnaire vide si le fichier n'existe pas
    """
    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, 'r', encoding='utf-8') as f:
                data = json.load(f)
                print(f"✅ Mémoire chargée depuis '{MEMORY_FILE}'")
                print(f"   Dernière sauvegarde : {data.get('last_saved', 'Inconnue')}")
                print(f"   Nombre d'informations : {len(data.get('memories', {}))}")
                return data
        except json.JSONDecodeError:
            print(f"⚠️  Erreur de lecture du fichier {MEMORY_FILE}")
            return {"memories": {}, "conversation_history": [], "last_saved": None}
    else:
        print(f"📝 Aucun fichier de mémoire trouvé. Création d'une nouvelle mémoire.")
        return {"memories": {}, "conversation_history": [], "last_saved": None}

def save_memory(memory_data):
    """
    Sauvegarde la mémoire dans le fichier JSON.

    Args:
        memory_data: Dictionnaire contenant les données de mémoire
    """
    memory_data['last_saved'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    try:
        with open(MEMORY_FILE, 'w', encoding='utf-8') as f:
            json.dump(memory_data, f, indent=2, ensure_ascii=False)
        print(f"💾 Mémoire sauvegardée dans '{MEMORY_FILE}'")
    except Exception as e:
        print(f"❌ Erreur lors de la sauvegarde : {e}")

def display_memory(memory_data):
    """Affiche le contenu de la mémoire."""
    print("\n" + "=" * 60)
    print("📚 CONTENU DE LA MÉMOIRE")
    print("=" * 60)

    memories = memory_data.get('memories', {})
    if memories:
        print("\n🔑 Informations stockées :")
        for key, value in memories.items():
            print(f"   • {key}: {value}")
    else:
        print("\n   Aucune information stockée")

    history = memory_data.get('conversation_history', [])
    if history:
        print(f"\n💬 Historique de conversation ({len(history)} échanges) :")
        for i, exchange in enumerate(history[-5:], 1):  # Afficher les 5 derniers
            print(f"   [{i}] Vous: {exchange['user']}")
            print(f"       Agent: {exchange['agent'][:80]}...")

    last_saved = memory_data.get('last_saved')
    if last_saved:
        print(f"\n⏰ Dernière sauvegarde : {last_saved}")

    print("=" * 60 + "\n")

# Chargement de la mémoire au démarrage
memory_data = load_memory()

print("=" * 60)
print("  Agent avec Stockage JSON (Mémoire Persistante)")
print("=" * 60)
print("La mémoire est automatiquement sauvegardée dans 'memory.json'")
print("et rechargée à chaque démarrage.")
print("-" * 60)
print("Commandes spéciales :")
print("  - 'souviens-toi [clé]=[valeur]' : Enregistre une information")
print("  - 'rappelle [clé]' : Récupère une information")
print("  - 'show' : Affiche toute la mémoire")
print("  - 'export' : Affiche le JSON brut")
print("  - 'clear' : Efface toute la mémoire")
print("  - 'save' : Sauvegarde manuelle")
print("  - 'exit' ou 'quit' : Quitter (sauvegarde auto)")
print("-" * 60)

# Afficher la mémoire existante au démarrage
if memory_data.get('memories') or memory_data.get('conversation_history'):
    display_memory(memory_data)

while True:
    try:
        user_input = input("\nVous : ").strip()

        if not user_input:
            continue

        # Commande de sortie
        if user_input.lower() in ["exit", "quit"]:
            save_memory(memory_data)
            print("\n👋 Au revoir ! Mémoire sauvegardée.")
            break

        # Afficher la mémoire
        if user_input.lower() == "show":
            display_memory(memory_data)
            continue

        # Exporter le JSON brut
        if user_input.lower() == "export":
            print("\n" + "=" * 60)
            print("📄 EXPORT JSON")
            print("=" * 60)
            print(json.dumps(memory_data, indent=2, ensure_ascii=False))
            print("=" * 60 + "\n")
            continue

        # Sauvegarder manuellement
        if user_input.lower() == "save":
            save_memory(memory_data)
            continue

        # Effacer la mémoire
        if user_input.lower() == "clear":
            memory_data = {"memories": {}, "conversation_history": [], "last_saved": None}
            save_memory(memory_data)
            print("✅ Mémoire effacée et fichier réinitialisé.")
            continue

        # Enregistrer une information (format: souviens-toi clé=valeur)
        if user_input.lower().startswith("souviens-toi"):
            parts = user_input[len("souviens-toi"):].strip()
            if "=" in parts:
                key, value = parts.split("=", 1)
                key = key.strip()
                value = value.strip()
                memory_data['memories'][key] = value
                save_memory(memory_data)
                print(f"✅ Mémorisé : {key} = {value}")
            else:
                print("⚠️  Format : souviens-toi clé=valeur")
            continue

        # Rappeler une information (format: rappelle clé)
        if user_input.lower().startswith("rappelle"):
            key = user_input[len("rappelle"):].strip()
            if key in memory_data['memories']:
                value = memory_data['memories'][key]
                print(f"💡 {key} = {value}")

                # Demander aussi à l'agent
                prompt = f"Contexte : {key} est {value}. Question : {key} ?"
                response = reactive_agent(prompt)
                print(f"\nAgent : {response}")
            else:
                print(f"❌ Aucune information trouvée pour '{key}'")
                print(f"📋 Clés disponibles : {list(memory_data['memories'].keys())}")
            continue

        # Construire le contexte avec la mémoire
        context = ""
        if memory_data['memories']:
            context = "Informations connues :\n"
            for key, value in memory_data['memories'].items():
                context += f"- {key}: {value}\n"
            context += f"\nQuestion : {user_input}"
        else:
            context = user_input

        # Envoyer à l'agent
        response = reactive_agent(context)
        print(f"\nAgent : {response}")

        # Sauvegarder l'échange dans l'historique
        memory_data['conversation_history'].append({
            "user": user_input,
            "agent": response,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

        # Limiter l'historique à 20 échanges
        if len(memory_data['conversation_history']) > 20:
            memory_data['conversation_history'] = memory_data['conversation_history'][-20:]

        # Sauvegarde automatique après chaque échange
        save_memory(memory_data)

    except KeyboardInterrupt:
        print("\n\n⚠️  Interruption détectée")
        save_memory(memory_data)
        print("👋 Au revoir ! Mémoire sauvegardée.")
        break
    except Exception as e:
        print(f"\n❌ Erreur : {e}")

print(f"\n📁 La mémoire a été sauvegardée dans : {os.path.abspath(MEMORY_FILE)}")
print("💡 Relancez le script pour recharger automatiquement la mémoire !")
