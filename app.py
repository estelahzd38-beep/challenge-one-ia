import streamlit as st

st.title("FraudGuard AI - Agente Inteligente de Prevención de Fraudes")

st.write(
    "Consulta información sobre prevención de fraudes, phishing y seguridad digital."
)

# Leer documento de conocimiento
with open("documentos/guia_prevencion_fraudes.txt", "r", encoding="utf-8") as archivo:
    conocimiento = archivo.read()


# Función para buscar información relacionada  
def buscar_respuesta(pregunta, texto):
    pregunta = pregunta.lower()

    fragmentos = texto.split("\n\n")

    # Buscar definiciones directas
    if "qué es" in pregunta or "que es" in pregunta:

        tema = pregunta.replace("¿", "").replace("?", "")
        tema = tema.replace("qué es", "").replace("que es", "").strip()

        for fragmento in fragmentos:

            if tema.lower() in fragmento.lower():

                lineas = fragmento.split("\n")

                respuesta = ""

                for linea in lineas:
                    if not linea.strip().startswith(("1.", "2.", "3.", "¿")):
                        respuesta += linea + "\n"

                if respuesta.strip():
                    return respuesta

    # Búsqueda general
    palabras = pregunta.split()

    resultados = []

    for fragmento in fragmentos:

        puntuacion = 0

        for palabra in palabras:
            if palabra in fragmento.lower():
                puntuacion += 1

        if puntuacion > 0:
            resultados.append((puntuacion, fragmento))

    if resultados:

        resultados.sort(key=lambda x: x[0], reverse=True)

        respuesta = ""

        for puntuacion, fragmento in resultados[:2]:
            respuesta += fragmento + "\n\n"

        return respuesta

    return "No encontré información relacionada en el documento."
# Entrada del usuario
pregunta = st.text_input("Escribe tu pregunta:")


if pregunta:

    respuesta = buscar_respuesta(pregunta, conocimiento)

    st.write("### Respuesta del Agente:")
    st.write(respuesta)