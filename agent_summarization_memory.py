import sys
import os

# Configure l'encodage UTF-8 pour la console Windows
if sys.platform == "win32":
    os.system("chcp 65001 >nul")
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    sys.stdin.reconfigure(encoding='utf-8')

from langchain_community.llms import Ollama
from langchain_core.messages import HumanMessage, AIMessage

# Configuration du modèle
llm = Ollama(model="mistral")

# Stockage de l'historique et du résumé
chat_history = []
conversation_summary = ""
SUMMARY_THRESHOLD = 6  # Résumer après 6 messages (3 échanges)

def summarize_conversation(messages):
    """
    Résume une liste de messages en un texte court.

    Args:
        messages: Liste de HumanMessage et AIMessage

    Returns:
        Résumé de la conversation
    """
    if not messages:
        return ""

    # Construire le texte de la conversation
    conversation_text = "\n".join([
        f"{'Humain' if isinstance(msg, HumanMessage) else 'Assistant'}: {msg.content}"
        for msg in messages
    ])

    # Demander au LLM de résumer
    prompt = f"""Résume la conversation suivante en 2-3 phrases courtes, en gardant les informations importantes :

{conversation_text}

Résumé concis :"""

    summary = llm.invoke(prompt)
    return summary.strip()

def get_context():
    """
    Construit le contexte pour la prochaine requête.
    Combine le résumé et les messages récents.
    """
    global conversation_summary, chat_history

    context_parts = []

    # Ajouter le résumé s'il existe
    if conversation_summary:
        context_parts.append(f"Résumé de la conversation précédente:\n{conversation_summary}")

    # Ajouter les 4 derniers messages (pour le contexte immédiat)
    recent_messages = chat_history[-4:]
    if recent_messages:
        recent_text = "\n".join([
            f"{'Humain' if isinstance(msg, HumanMessage) else 'Assistant'}: {msg.content}"
            for msg in recent_messages
        ])
        context_parts.append(f"\nConversation récente:\n{recent_text}")

    return "\n\n".join(context_parts) if context_parts else ""

def update_summary():
    """
    Met à jour le résumé si l'historique dépasse le seuil.
    """
    global conversation_summary, chat_history

    if len(chat_history) >= SUMMARY_THRESHOLD:
        print("\n🔄 Résumé de la conversation en cours...")

        # Résumer tout l'historique
        new_summary = summarize_conversation(chat_history)

        # Combiner avec l'ancien résumé si existant
        if conversation_summary:
            combined = f"{conversation_summary}\n{new_summary}"
            conversation_summary = llm.invoke(
                f"Résume ces deux résumés en un seul résumé cohérent:\n\n{combined}\n\nRésumé final:"
            ).strip()
        else:
            conversation_summary = new_summary

        # Garder seulement les 2 derniers messages
        chat_history = chat_history[-2:]

        print(f"✓ Résumé mis à jour : {conversation_summary}")

print("=" * 60)
print("  Agent avec Mémoire Résumée (Summarization Memory)")
print("=" * 60)
print("L'agent résume automatiquement l'historique pour économiser")
print("de la mémoire tout en gardant le contexte important.")
print("-" * 60)
print("Commandes :")
print("  - 'summary' : Afficher le résumé actuel")
print("  - 'history' : Afficher l'historique complet")
print("  - 'stats' : Afficher les statistiques de mémoire")
print("  - 'clear' : Effacer la mémoire")
print("  - 'exit' ou 'quit' : Quitter")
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

        # Afficher le résumé
        if user_input.lower() == "summary":
            if conversation_summary:
                print(f"\n📝 Résumé de la conversation :")
                print(f"   {conversation_summary}")
            else:
                print("\n📝 Aucun résumé disponible (conversation trop courte).")
            continue

        # Afficher l'historique complet
        if user_input.lower() == "history":
            print("\n--- Historique de conversation ---")
            if conversation_summary:
                print(f"📝 Résumé : {conversation_summary}\n")

            if chat_history:
                print("Messages récents :")
                for msg in chat_history:
                    if isinstance(msg, HumanMessage):
                        print(f"Humain: {msg.content}")
                    elif isinstance(msg, AIMessage):
                        print(f"AI: {msg.content}")
            else:
                print("Aucun message récent.")
            continue

        # Afficher les statistiques
        if user_input.lower() == "stats":
            print("\n📊 Statistiques de mémoire :")
            print(f"   Messages en mémoire : {len(chat_history)}")
            print(f"   Résumé actif : {'Oui' if conversation_summary else 'Non'}")
            print(f"   Seuil de résumé : {SUMMARY_THRESHOLD} messages")
            if conversation_summary:
                print(f"   Taille du résumé : {len(conversation_summary)} caractères")
            continue

        # Effacer la mémoire
        if user_input.lower() == "clear":
            chat_history.clear()
            conversation_summary = ""
            print("\n✓ Mémoire effacée.")
            continue

        # Construire le prompt avec contexte
        context = get_context()

        if context:
            full_prompt = f"{context}\n\nHumain: {user_input}\nAssistant:"
        else:
            full_prompt = f"Humain: {user_input}\nAssistant:"

        # Envoyer à Ollama
        response = llm.invoke(full_prompt)

        # Sauvegarder dans l'historique
        chat_history.append(HumanMessage(content=user_input))
        chat_history.append(AIMessage(content=response))

        print(f"\nAgent : {response}")

        # Mettre à jour le résumé si nécessaire
        update_summary()

    except KeyboardInterrupt:
        print("\n\nInterruption détectée. Au revoir !")
        break
    except Exception as e:
        print(f"\nErreur : {e}")

print("\n💡 La mémoire résumée permet de maintenir le contexte tout en")
print("   économisant des tokens et de la mémoire !")
