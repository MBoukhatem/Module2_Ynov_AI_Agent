import subprocess
import sys
import io
import os

# Configure l'encodage UTF-8 pour la console Windows
if sys.platform == "win32":
    os.system("chcp 65001 >nul")
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    sys.stdin.reconfigure(encoding='utf-8')

def reactive_agent(prompt):
    """Envoie une requête à Ollama et retourne la réponse."""
    r = subprocess.run(["ollama","run","mistral",prompt],capture_output=True,text=True,encoding='utf-8',errors='replace')
    return r.stdout.strip()

# Variable pour mémoriser le prénom de l'utilisateur
user_name = None

print("Agent avec mémoire - Tapez 'exit' ou 'quit' pour quitter")
print("-" * 60)

while True:
    msg = input("Vous : ")

    # Commande de sortie
    if msg.lower() in ["quit","exit"]:
        print("Au revoir !")
        break

    # Détection du prénom
    if "je m'appelle" in msg.lower():
        user_name = msg.split()[-1]
        print(f"Enchanté {user_name} !")

    # Rappel du prénom
    elif "mon nom" in msg.lower() and user_name:
        print(f"Tu t'appelles {user_name}.")

    # Demande de prénom si oublié
    elif "mon nom" in msg.lower() and not user_name:
        print("Je ne me souviens pas de ton nom, désolé.")

    # Sinon, envoi à l'agent réactif
    else:
        # Enrichir le prompt avec le prénom si connu
        if user_name:
            enriched_prompt = f"L'utilisateur s'appelle {user_name}. Question : {msg}"
        else:
            enriched_prompt = msg

        print("Agent :", reactive_agent(enriched_prompt))
