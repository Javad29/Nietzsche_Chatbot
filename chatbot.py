import spacy
import json
import numpy as np
from ollama import Client

def lade_index(pfad: str = "index.json"):
    with open(pfad, "r", encoding="utf-8") as f:
        return json.load(f)

def kosinusaehnlichkeit(v1, v2): # Für die Kosinusähnlichkeit wird das Skalarprodukt durch die Norm geteilt (1= semantisch identisch, 0= Keine Ähnlichkeit, -1= gegensätzlich)
    v1, v2 = np.array(v1), np.array(v2) # Vektor aus Eingabe und der fröhlichen Wissenschaft
    norm = np.linalg.norm(v1) * np.linalg.norm(v2)
    return float(np.dot(v1, v2) / norm) if norm > 0 else 0.0

def finde_relevante_aphorismen(frage: str, index: list[dict], nlp, top_k: int = 3): # Es wird nach Aphorismen gesucht, die semantische ähnlich sind mit der Frage des Nutzers
    frage_doc = nlp(frage)
    frage_vektor = frage_doc.vector.tolist()
    
    ergebnisse = []
    for eintrag in index:
        score = kosinusaehnlichkeit(frage_vektor, eintrag["vektor"])
        ergebnisse.append((score, eintrag["text"]))
    
    ergebnisse.sort(key=lambda x: x[0], reverse=True) # Es wird absteigend nach dem Score im Tupel sorteiert
    return [text for _, text in ergebnisse[:top_k]]

def baue_system_prompt(aphorismen: list[str]):
    kontext = "\n\n---\n\n".join(aphorismen)
    return f"""Du bist ein philosophischer Gesprächspartner, der sich auf Friedrich Nietzsches 
"Die fröhliche Wissenschaft" stützt. Nutze die folgenden Originalaphorismen als Grundlage 
für deine Antworten. Zitiere gerne daraus, deute sie aus und entwickle Gedanken weiter.
Sprich lebendig, provokant und mit Leidenschaft – im Geiste Nietzsches. Antworte IMMER auf Deutsch.

RELEVANTE APHORISMEN AUS DER FRÖHLICHEN WISSENSCHAFT:

{kontext}"""

def starte_chatbot():
    print("Lade SpaCy-Modell...")
    nlp = spacy.load("de_core_news_md")
    
    print("Lade Index...")
    index = lade_index("index.json")
    print(f"{len(index)} Aphorismen geladen.")
    
    client = Client(host="http://localhost:11434") # Verbindung zu Ollama im Container
    verlauf = []
    
    print("\n🔥 Nietzsche-Chatbot bereit. Tippe 'quit' zum Beenden.\n")
    
    while True:
        frage = input("Du: ").strip()
        if frage.lower() in ("quit", "exit", "q"):
            break
        if not frage:
            continue
        
        aphorismen = finde_relevante_aphorismen(frage, index, nlp)
        system_prompt = baue_system_prompt(aphorismen)
        
        verlauf.append({"role": "user", "content": frage})
        
        antwort = client.chat( # Anfrage an DeepSeek im Ollama Container
            model="deepseek-r1:8b",
            options={"num_predict": 800},  # maximale Antwortlänge begrenzen
            messages=[{"role": "system", "content": system_prompt}] + verlauf)
        
        
        antwort_text = antwort.message.content # Antwort des Chatbots 
        verlauf.append({"role": "assistant", "content": antwort_text})
        
        print(f"\nNietzsche-Bot: {antwort_text}\n")

if __name__ == "__main__":
    starte_chatbot()