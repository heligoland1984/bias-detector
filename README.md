# Bias Detector

Aplikacja do wykrywania bledow poznawczych w pytaniach ankietowych i scenariuszach badan UX.

## Co robi?

Wklejasz pytania z ankiety lub scenariusza badawczego, a aplikacja wykrywa:
- Pytania sugestywne (leading questions)
- Efekt zakotwiczenia (anchoring)
- Framing effect (efekt ramowania)
- Double-barreled questions (dwa pytania w jednym)
- Pytania z zalozeniem (loaded questions)

Dla kazdego pytania zwraca wykryty blas, wyjasnienie i poprawiona wersje.

## Technologie

- Python
- Streamlit
- Ollama (llama3.2)

## Uruchomienie lokalne

1. Zainstaluj zaleznosci:
pip install streamlit requests

2. Uruchom Ollama:
ollama pull llama3.2
ollama serve

3. Uruchom aplikacje:
streamlit run app.py

## Autor

Karol Bontron - projekt portfolio z zakresu kognitywistyki i AI UX
