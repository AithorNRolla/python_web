import streamlit as st
import httpx as http
import pandas as pd
import matplotlib.pyplot as plt

URL_BASE = "http://10.95.146.206:8002" #http://localhost:8001"

#PARA QUE CORRA EL EJERCICIO NECESITAMOS 3 CONSOLAS ABIERTAS!!!!

st.title("Gestión de Formación")

tab1,tab2,tab3=st.tabs(["Alta Estudiante", "Buscar por Rango", "Medias por Curso"])

#Bloque 1 metemos bichitos:
with tab1:
    st.subheader("Nuevo Estudiante")
    nombre=st.text_input("Nombre")
    curso=st.text_input("Curso")
    email=st.text_input("Email")
    calificacion=st.number_input("Calificación", min_value=0.0, max_value=10.0, step=0.1)

    if st.button("Guardar estudiante"):
        datos = {
            "nombre": nombre,
            "curso": curso,
            "email": email,
            "calificacion": calificacion
        }
        resp = http.post(f"{URL_BASE}/estudiantes", json=datos)
        if resp.status_code == 201:
            st.success("Estudiante dado de alta correctamente")
        else:
            st.error(f"No se pudo dar de alta (Error {resp.status_code})")
            
#Bloque 2 metemos las notas: 
with tab2: 
    st.subheader("Búsqueda por rango de calificaciones")
    nota_min=st.number_input("Nota mínima", min_value=0.0, max_value=10.0, value=5.0, step=0.1)
    nota_max=st.number_input("Nota máxima", min_value=0.0, max_value=10.0, value=10.0, step=0.1)

    if st.button("Buscar"):
        resp=http.get(f"{URL_BASE}/estudiantes/{nota_min}/{nota_max}")
        lista_estudiantes = resp.json()
        if lista_estudiantes:
            df=pd.DataFrame(lista_estudiantes)
            st.dataframe(df)
        else:
            st.info("No hay estudiantes en ese rango de notas")
                    
#Bloque 3 metemos rango notas: (esta parte me ha dado error en streamlite)
#with tab3: 
#    st.subheader("Búsqueda por rango de calificaciones")
#    nota_min=st.number_input("Nota mínima", min_value=0.0, max_value=10.0, value=5.0, step=0.1)
#    nota_max=st.number_input("Nota máxima", min_value=0.0, max_value=10.0, value=10.0, step=0.1)
#    if st.button("Buscar"):
#        resp=http.get(f"{URL_BASE}/estudiantes/{nota_min}/{nota_max}")
#        lista_estudiantes=resp.json()
#        if lista_estudiantes:
#            df=pd.DataFrame(lista_estudiantes)
#            st.dataframe(df)
#        else:
#            st.info("No hay estudiantes en ese rango de notas")
    
#Bloque 4 gráficos: 
with tab3:
    st.subheader("Nota media por curso")
    if st.button("Mostrar gráfico de medias"):
        resp=http.get(f"{URL_BASE}/cursos/media")
        datos_medias = resp.json()
        if datos_medias:
            df=pd.DataFrame(datos_medias)
            fig,barras = plt.subplots()
            fig.patch.set_alpha(0.0)
            barras.patch.set_alpha(0.0)
            barras.bar(df["curso"], df["media"])
            barras.set_ylabel("Nota media")
            barras.set_title("Media por curso")
            st.pyplot(fig)
