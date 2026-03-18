# ================================
# IMPORTACIONES
# ================================
import streamlit as st
import string
import pandas as pd

# ================================
# TÍTULO DE LA APP
# ================================
st.title("🔐 Cifrado ENK")

# ================================
# DEFINICIÓN DE LETRAS A-Z
# ================================
letras = list(string.ascii_uppercase)

# ================================
# TABLA DE CIFRADO (CON EMOJIS)
# Cada letra tiene: emoji + número + kanji
# ================================
tabla = [
    "🔴1火","🔵2水","🟢3木","🟡4土","⚫5闇","⚪6光","🟣7風","🟠8空","🌸9心","⚙️10金",
    "🔺11山","🌊12海","🌙13月","☀️14日","⭐15星","❄️16雪","🔥17炎","🌪️18嵐","🌿19草","🪨20石",
    "🌀21霧","🌈22虹","⚡23雷","🌸24花","🌍25地","💧26雨"
]

# ================================
# DICCIONARIOS
# - diccionario: para cifrar
# - diccionario_inv: para descifrar
# ================================
diccionario = {letras[i]: tabla[i] for i in range(26)}
diccionario_inv = {tabla[i]: letras[i] for i in range(26)}

# ================================
# FUNCIÓN PARA CIFRAR
# Convierte texto → códigos
# ================================
def cifrar(texto):
    resultado = []
    for letra in texto.upper():
        if letra in diccionario:
            resultado.append(diccionario[letra])
        else:
            resultado.append(letra)  
    return " ".join(resultado)

# ================================
# FUNCIÓN PARA DESCIFRAR
# Convierte códigos → texto
# ================================
def descifrar(texto):
    partes = texto.split()
    resultado = []
    
    for p in partes:
        if p in diccionario_inv:
            resultado.append(diccionario_inv[p])
        else:
            resultado.append("?") 
    
    return "".join(resultado)

# ================================
# INTERFAZ DE USUARIO
# ================================

# Selector de modo
opcion = st.radio("Selecciona una opción:", ["Cifrar", "Descifrar"])

# Caja de texto
texto = st.text_area("Escribe el texto:")

# Botón para procesar
if st.button("Procesar"):
    if opcion == "Cifrar":
        st.subheader(" Resultado cifrado:")
        st.write(cifrar(texto))
    else:
        st.subheader(" Resultado descifrado:")
        st.write(descifrar(texto))

# ================================
# TABLA VISUAL 
# ================================
st.subheader("Tabla de Cifrado")

# Crear lista para la tabla
tabla_visual = []
for i in range(26):
    tabla_visual.append({
        "Letra": letras[i],
        "Código": tabla[i]
    })

# Convertir a DataFrame
df = pd.DataFrame(tabla_visual)

# Mostrar tabla completa 
altura = (len(df) + 1) * 35

st.dataframe(df, use_container_width=True, hide_index=True, height=altura)