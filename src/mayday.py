from collections import Counter, defaultdict
import csv
from typing import NamedTuple
from datetime import datetime, date, time

Vuelo = NamedTuple("Vuelo",     
  [("operador", str), # Compañía aérea que operaba el vuelo (opcional)
   ("codigo", str),   # Código de vuelo (opcional)
   ("ruta", str),     # Ruta del vuelo (opcional)
   ("modelo", str)])  # Modelo de avión que operaba el vuelo (opcional)

Desastre   = NamedTuple("Desastre",     
  [("fecha", date),                 # Fecha del desastre aéreo
    ("hora", time | None),        # Hora del desastre (opcional)  
    ("localizacion", str),        # Localización del desastre
    ("supervivientes",int),       # Supervivientes
    ("fallecidos",int),           # Fallecidos    
    ("fallecidos_en_tierra",int), # Fallecidos en tierra (no eran pasajeros del vuelo)
    ("operacion",str),        # Momento operativo del vuelo cuando ocurrió el desastre   
    ("vuelos", list[Vuelo])]) # Vuelos implicados en el desastre


def lee_desastres(ruta:str)->list[Desastre]:
    with open(ruta, encoding="utf-8") as f:
        lector = csv.reader(f,delimiter=";")
        next(lector)
        res = []
        for fecha, hora, loalizacion,operador,codigo,ruta, modelo, supervivientes, fallecidos, fallecidos_en_tierra,operacion in lector:
            fecha = parsea_fecha(fecha)
            hora = parsea_hora(hora)
            supervivientes = int(supervivientes)
            fallecidos  = int(fallecidos)
            fallecidos_en_tierra = int(fallecidos_en_tierra)
            vuelos = parsea_vuelos(operador,codigo,ruta,modelo)
            tupla = Desastre(fecha, hora, loalizacion, supervivientes, fallecidos, fallecidos_en_tierra,operacion,vuelos)
            res.append(tupla)
    return res
            
            
def parsea_fecha(fecha:str) -> date:
    fecha = datetime.strptime(fecha, "%d/%m/%Y").date()
    return fecha

def parsea_hora(hora:str) -> time:
    if not hora:
        return None
    else:
        hora = datetime.strptime(hora,"%H:%M").time()
        return hora

def parsea_vuelos(operadores:str,\
                  codigos:str,\
                  rutas:str,\
                  modelos:str) -> list[Vuelo]:
    res = []
    operador = operadores.split("/")
    codigo = codigos.split("/") 
    ruta = rutas.split("/")
    modelo = modelos.split("/")
    for op,cod, rut, mod in zip(operador,codigo,ruta,modelo):
        tupla = Vuelo(op,cod,rut,mod)
        res.append(tupla) 
    return res

#Ejercicio 2
def desastres_con_fallecidos_en_tierra(desastres:list[Desastre],n:int|None=None)\
                                          ->list[tuple[str,date,time,int]]:
    res = []
    for e in desastres:
        if e.fallecidos_en_tierra>0:
            res.append((e.localizacion,e.fecha,e.hora,e.fallecidos_en_tierra))
    orden = sorted(res, key=lambda t:t[3],reverse=True)[:n]
    return orden

#Ejercicio 3
def decada_mas_colisiones(desastres:list[Desastre]) -> tuple[int,int]:
    dicc = defaultdict(int)
    for e in desastres:
        if len(e.vuelos)>=2:
            decada = (e.fecha.year//10)*10
            dicc[decada] += 1
    return max(dicc.items(), key=lambda t:t[1])

#Ejercicio 4
def mayor_periodo_sin_desastres(desastres:list[Desastre],
                                operacion:str|None=None)-> tuple[date, date, int]:
    lista = []
    for e in desastres:
        if operacion == None or e.operacion == operacion:
            lista.append(e.fecha)
    lista.sort()
    res = []
    for i in range(len(lista)-1):
        diferencia = (lista[i+1]-lista[i]).days
        res.append((lista[i],lista[i+1],diferencia))
    return max(res, key=lambda t:t[2])
        
            