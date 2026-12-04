import httpx as http
from model.estudiantes_model import Estudiante,Alumno,CursoMedia #CursoMedia añadido para la 2ºparte del ejercicio. 
class Formacion_Service:
    url="http://10.95.146.206:8001/alumnos"           #"http://localhost:8000/alumnos" original, cambiada al 8001 para docker. 
    
    def alta_estudiante(self,estudiante:Estudiante):
        try:
            alumno:Alumno=Alumno(estudiante.nombre,estudiante.curso,estudiante.email,estudiante.calificacion)
            print(vars(alumno))
            respuesta = http.post(self.url,json=vars(alumno))
            respuesta.raise_for_status()
            return True
        except http.HTTPStatusError as e:
            print(e)
            return False

         
    def buscar_por_rango(self,min:float,max:float):
        resp=http.get(self.url)
        alumnos=resp.json()
        alumnos=list(filter(lambda a:a["nota"]>=min and a["nota"]<=max,alumnos)) #lista de alumnos filtrados
        return list(map(lambda a:Estudiante(nombre=a["nombre"],curso=a["curso"],email=a["email"],calificacion=a["nota"]),alumnos))
    #Añadido para 2º parte, ayuda de la IA:  
    def medias_curso(self):
    #pedimos la API vieja:
        resp=http.get(self.url)
        alumnos=resp.json()
        
    #creamos carpetitas:
        notas_por_curso={}
        for a in alumnos:
            curso=a["curso"]
            nota=a["nota"]
            if curso not in notas_por_curso:
                notas_por_curso[curso]=[]
            notas_por_curso[curso].append(nota)
            
    #calculamos la media aquí:
        resultado=[]
        for curso,lista_notas in notas_por_curso.items():
            media=sum(lista_notas)/len(lista_notas)
            resultado.append(CursoMedia(curso=curso,media=round(media,2)))
        return resultado 