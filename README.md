# Ziel:
Es soll ein philosophischer Chatbot erstellt werden, der in Nietzsche's Werk "Die fröhliche Wissenschaft" (das Werk) verwurzelt ist. Anstatt sich ausschließlich auf das vortrainierte Wissen zu stützen wird das hinter dem Chatbot stehende LLM durch relevante Informationen (das Werk) ergänzt, um darauf basierend passende Antworten zu generieren (Retrieval Augmented Generation) (https://www.iese.fraunhofer.de/blog/retrieval-augmented-generation-rag/).

# Inhalt:
In diesem Repository befinden sich vier Dateien:
1. Die fröhliche Wissenschaft als txt-Datei. Dieses Werk ist gemeinfrei und kann kostenlos genutzt und veröffentlicht werden (https://www.berliner-zeitung.de/article/diese-werke-sind-jetzt-gemeinfrei-130511)
2. Die Datei indexer.py. Damit wird das Werk in eine json-Datei umgewandelt, welche dann in chatbot.py weiter verwendet wird
3. index.json (s. 2.)
4. Die Datei chatbot.py. Mit dem Ausführen den Datei beginnt die phlosophischer Konversation mit dem Chatbot 

# Funktionsweise:
Frage → Suche nach semantisch relevanten Informationen in "Die fröhliche Wissenschaft" → Sprachmodell + Semantisch relevante Informationen aus dem Werk → Antwort

# Voraussetzungen:
- SpaCy: ist eine Python-Bibliothek für natürliche Sprachverarbeitung. In diesem Projekt wird SpaCy genutzt um Texte in numerische Vektoren umzuwandeln und deren semantische Ähnlichkeit zu berechnen.
- LLM: das verwendete LLM ist "deepseek-r1:8b". 
- Ollama: läuft in einem Podman-Container und verwaltet das DeepSeek Sprachmodell. Dabei wurde wie folgt vorgegangen:
    * Image herunterladen: Images → Pull → ollama/ollama
    * Container erstellen und starten: Images → Run → Name, Port, Volume ausfüllen → Start
    * DeepSeek herunterladen: Container Terminal → ollama pull deepseek-r1:8b

# Ergebnis:
Sind die Ergebnisse gut? Zitat Nietzsche: "Was sind denn zuletzt die Wahrheiten des Menschen? – Es sind die unwiderlegbaren Irrthümer des Menschen."

     