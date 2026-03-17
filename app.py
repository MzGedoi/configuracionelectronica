import streamlit as st

# Orden de llenado (regla de Aufbau)
orbitales = [
    ("1s", 2), ("2s", 2), ("2p", 6), ("3s", 2), ("3p", 6),
    ("4s", 2), ("3d", 10), ("4p", 6), ("5s", 2), ("4d", 10),
    ("5p", 6), ("6s", 2), ("4f", 14), ("5d", 10), ("6p", 6),
    ("7s", 2), ("5f", 14), ("6d", 10), ("7p", 6)
]

def configuracion_electronica(Z):
    config = ""
    for orb, max_e in orbitales:
        if Z <= 0:
            break
        e = min(Z, max_e)
        config += f"{orb}{e} "
        Z -= e
    return config.strip()

st.title("Configuración Electrónica")
st.write("Ingresa el número de protones (número atómico):")

Z = st.number_input("Número de protones", min_value=1, max_value=118, step=1)

if st.button("Calcular"):
    resultado = configuracion_electronica(int(Z))
    st.success(f"Configuración electrónica: {resultado}")

st.markdown("---")
st.markdown("### Cómo usar en GitHub + Streamlit Cloud")
st.markdown("""
1. Guarda este archivo como **app.py**
2. Súbelo a un repositorio en GitHub
3. Ve a https://streamlit.io/cloud
4. Conecta tu repositorio
5. Selecciona el archivo app.py
6. ¡Listo! tu app estará online 🚀
""")
