import spacy
import json
import re

def lade_und_chunk_buch(pfad: str):
    """Teilt den Text in eine Liste von Aphorsimen auf."""
    with open(pfad, "r", encoding="utf-8") as f:
        text = f.read()
    
   # Übermäßige Leerzeilen bereinigen
    text = re.sub(r'\n{3,}', '\n\n', text)
    
    # Das Buch wird an den in Aphorismen aufgeteilt
    aphorismen = re.split(r'^\d+\.\s*$', text, flags=re.MULTILINE) # Das Buch wird an den Stellen gespalten an denen ein Aporsimus mit seiner Nummeriung anfängt
    
    # Leere Einträge und Whitespace bereinigen
    chunks = [a.strip() for a in aphorismen if len(a.strip()) > 100]
    
    return chunks

def indexiere_buch(pfad: str, ausgabe: str = "index.json"):
    print("Lade SpaCy-Modell...")
    nlp = spacy.load("de_core_news_md") # Deutsches Spacy Modell wird geladen
    
    print("Zerlege Buch in Aphorismen...")
    chunks = lade_und_chunk_buch(pfad) # Mit Hilfe der Funktion s.o. wird Nietzsches fröhliche Wissenschaft in eine Liste von Strings umgewandelt, wobei jeder String ein Aphorismus ist
    print(f"{len(chunks)} Aphorismen gefunden.")
    
    print("Berechne Vektoren (das dauert einen Moment)...")
    index = [] # Es entsteht eine neue Liste mit Index, dem Aphorismus und dem Vektor des Aphorismus um 
    for i, chunk in enumerate(chunks):
        doc = nlp(chunk)
        index.append({
            "id": i,
            "text": chunk,
            "vektor": doc.vector.tolist()
        })
        if i % 50 == 0:
            print(f"  {i}/{len(chunks)} verarbeitet...")
    
    with open(ausgabe, "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False) # Die Variable Index wird als Json-Datei gespeichert
    
    print(f"Index gespeichert: {ausgabe}")

if __name__ == "__main__": # Nur wenn indexer.py direkt im Terminal ausgeführt wird, wird der Index erstellt
    indexiere_buch("C:/Users/mousa/Documents/data_science/Projekte/Nietzsche_Chatbot/froehliche_wissenschaft.txt")  