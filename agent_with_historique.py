import sys
import os

# Configure l'encodage UTF-8 pour la console Windows
if sys.platform == "win32":
    os.system("chcp 65001 >nul")
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    sys.stdin.reconfigure(encoding='utf-8')

from langchain_community.llms import Ollama
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.messages import HumanMessage, AIMessage

# Configuration du modèle
llm = Ollama(model="mistral")

# Stockage de l'historique
chat_history = []

print("=" * 60)
print("  Agent avec Historique (LangChain + Ollama)")
print("=" * 60)
print("Tapez 'exit' ou 'quit' pour quitter")
print("Tapez 'history' pour voir l'historique complet")
print("Tapez 'clear' pour effacer l'historique")
print("-" * 60)

while True:
    try:
        user_input = input("\nVous : ").strip()

        if not user_input:
            continue

        # Commande de sortie
        if user_input.lower() in ["exit", "quit"]:
            print("\nAu revoir !")
            break

        # Afficher l'historique
        if user_input.lower() == "history":
            print("\n--- Historique de conversation ---")
            if not chat_history:
                print("Aucun historique disponible.")
            else:
                for msg in chat_history:
                    if isinstance(msg, HumanMessage):
                        print(f"Humain: {msg.content}")
                    elif isinstance(msg, AIMessage):
                        print(f"AI: {msg.content}")
            continue

        # Effacer l'historique
        if user_input.lower() == "clear":
            chat_history.clear()
            print("\nHistorique effacé.")
            continue

        # Construire le contexte avec l'historique
        context = "\n".join([
            f"{'Humain' if isinstance(msg, HumanMessage) else 'Assistant'}: {msg.content}"
            for msg in chat_history[-10:]  # Garder les 10 derniers messages
        ])

        # Créer le prompt avec contexte
        if context:
            full_prompt = f"Historique de conversation:\n{context}\n\nHumain: {user_input}\nAssistant:"
        else:
            full_prompt = f"Humain: {user_input}\nAssistant:"

        # Envoyer à Ollama
        response = llm.invoke(full_prompt)

        # Sauvegarder dans l'historique
        chat_history.append(HumanMessage(content=user_input))
        chat_history.append(AIMessage(content=response))

        print(f"\nAgent : {response}")

    except KeyboardInterrupt:
        print("\n\nInterruption détectée. Au revoir !")
        break
    except Exception as e:
        print(f"\nErreur : {e}")
