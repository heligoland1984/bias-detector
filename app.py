import streamlit as st
import requests

SYSTEM_PROMPT = (
    "Jestes ekspertem w metodologii badan UX i psychologii kognitywnej. "
    "Analizujesz pytania ankietowe pod katem bledow poznawczych. "
    "Dla kazdego pytania sprawdzasz czy zawiera: "
    "pytanie sugestywne, efekt zakotwiczenia, framing effect, "
    "double-barreled question, pytanie z zalozeniem. "
    "Twoja odpowiedz zawiera: 1. WYKRYTY BLAS 2. WYJASNIENIE 3. POPRAWIONA WERSJA. "
    "Odpowiadaj po polsku."
)

def ask_ollama(prompt):
    response = requests.post(
        "http://localhost:11434/api/chat",
        json={
            "model": "llama3.2:latest",
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            "stream": False
        }
    )
    return response.json()["message"]["content"]

st.set_page_config(page_title="Bias Detector")
st.title("Bias Detector")
st.write("Wklej pytania z ankiety lub scenariusza badan UX (kazde pytanie w nowej linii).")

questions_input = st.text_area("Pytania do analizy", height=250)

if st.button("Analizuj") and questions_input:
    with st.spinner("Analizowanie pytan..."):
        prompt = "Przeanalizuj ponizsze pytania pod katem bledow poznawczych: " + questions_input
        result = ask_ollama(prompt)
    st.subheader("Wynik analizy")
    st.markdown(result)
    st.divider()
    st.download_button(
        label="Pobierz raport",
        data=result,
        file_name="raport_bias.txt",
        mime="text/plain"
    )
