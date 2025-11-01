import sys
import os

# Configure l'encodage UTF-8 pour la console Windows
if sys.platform == "win32":
    os.system("chcp 65001 >nul")
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    sys.stdin.reconfigure(encoding='utf-8')

from langchain_community.llms import Ollama
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

# Configuration du modèle LLM
llm = Ollama(model="mistral")

# Configuration des embeddings locaux (sentence-transformers)
print("Chargement du modèle d'embeddings (première fois peut être long)...")
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2",
    model_kwargs={'device': 'cpu'}
)

# Initialisation du vector store persistant
persist_directory = "./chroma_db"
vector_store = Chroma(
    collection_name="memories",
    embedding_function=embeddings,
    persist_directory=persist_directory
)

print("=" * 60)
print("  Agent avec Vector Store (Mémoire Persistante)")
print("=" * 60)
print("Commandes spéciales :")
print("  - 'souviens-toi de [info]' : Ajoute une information en mémoire")
print("  - 'rappelle-moi [sujet]' : Recherche dans la mémoire")
print("  - 'list' : Affiche toutes les mémoires")
print("  - 'clear' : Efface toutes les mémoires")
print("  - 'exit' ou 'quit' : Quitter")
print("-" * 60)

def add_memory(text):
    """Ajoute une information au vector store."""
    vector_store.add_texts([text])
    print(f"✓ Mémorisé : {text}")

def search_memory(query, k=3):
    """Recherche dans le vector store."""
    results = vector_store.similarity_search(query, k=k)
    if results:
        print(f"\n📚 Mémoires trouvées ({len(results)}) :")
        for i, doc in enumerate(results, 1):
            print(f"  {i}. {doc.page_content}")
        return [doc.page_content for doc in results]
    else:
        print("Aucune mémoire trouvée.")
        return []

def list_all_memories():
    """Liste toutes les mémoires."""
    try:
        # Récupère toutes les données de la collection
        collection = vector_store._collection
        all_data = collection.get()

        if all_data['documents']:
            print(f"\n📚 Toutes les mémoires ({len(all_data['documents'])}) :")
            for i, doc in enumerate(all_data['documents'], 1):
                print(f"  {i}. {doc}")
        else:
            print("Aucune mémoire enregistrée.")
    except Exception as e:
        print(f"Erreur lors de la récupération des mémoires : {e}")

def clear_all_memories():
    """Efface toutes les mémoires."""
    try:
        vector_store.delete_collection()
        print("✓ Toutes les mémoires ont été effacées.")
    except Exception as e:
        print(f"Erreur lors de l'effacement : {e}")

# Boucle principale
while True:
    try:
        user_input = input("\nVous : ").strip()

        if not user_input:
            continue

        # Commande de sortie
        if user_input.lower() in ["exit", "quit"]:
            print("\nAu revoir !")
            break

        # Lister toutes les mémoires
        if user_input.lower() == "list":
            list_all_memories()
            continue

        # Effacer toutes les mémoires
        if user_input.lower() == "clear":
            clear_all_memories()
            continue

        # Ajouter une mémoire
        if "souviens-toi" in user_input.lower() or "souviens toi" in user_input.lower():
            # Extraire l'information après "souviens-toi de"
            if " de " in user_input.lower():
                info = user_input.split(" de ", 1)[1]
            elif ":" in user_input:
                info = user_input.split(":", 1)[1].strip()
            else:
                # Prendre tout après "souviens-toi"
                parts = user_input.lower().split("souviens-toi")
                if len(parts) > 1:
                    info = parts[1].strip()
                else:
                    info = user_input

            add_memory(info)
            continue

        # Rechercher dans la mémoire
        if "rappelle-moi" in user_input.lower() or "rappelle moi" in user_input.lower():
            # Extraire la requête
            if " sur " in user_input.lower():
                query = user_input.split(" sur ", 1)[1]
            elif ":" in user_input:
                query = user_input.split(":", 1)[1].strip()
            else:
                # Prendre tout après "rappelle-moi"
                parts = user_input.lower().split("rappelle-moi")
                if len(parts) > 1:
                    query = parts[1].strip()
                else:
                    query = user_input

            memories = search_memory(query)

            # Poser la question à l'agent avec le contexte de la mémoire
            if memories:
                context = "\n".join(memories)
                prompt = f"Contexte des mémoires:\n{context}\n\nQuestion: {query}"
                response = llm.invoke(prompt)
                print(f"\nAgent : {response}")
            continue

        # Question normale à l'agent
        response = llm.invoke(user_input)
        print(f"\nAgent : {response}")

    except KeyboardInterrupt:
        print("\n\nInterruption détectée. Au revoir !")
        break
    except Exception as e:
        print(f"\nErreur : {e}")

print("\n💾 Les mémoires sont sauvegardées dans './chroma_db' et seront disponibles au prochain lancement.")
