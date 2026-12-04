from typing import List
from fastapi import APIRouter, HTTPException, Response,Depends
from service.alumnos_service import AlumnoService
from model.alumnos_model import Alumno
from security.security_config import require_admin,get_user
router=APIRouter()
alumno_service=AlumnoService()
@router.post(path="/alumnos",response_model=Alumno)
def alta_alumno(alumno:Alumno,response:Response,user=Depends(require_admin)):
    if alumno_service.alta_alumno(alumno):
        response.status_code=201
        return alumno
    raise HTTPException(status_code=409,detail="alumno con ese email ya estaba en ese curso")
@router.get(path="/alumnos",response_model=List[Alumno])
def todos_alumnos(user=Depends(get_user)):
    return alumno_service.todos_alumnos()
@router.get(path="/alumnos/porcurso",response_model=List[Alumno])
def alumnos_por_curso(curso:str):
    return alumno_service.alumnos_curso(curso)  
@router.delete(path="/alumnos",response_model=Alumno|None)
def eliminar_alumno(email:str,user=Depends(require_admin)):
    return alumno_service.eliminar_alumno(email) 