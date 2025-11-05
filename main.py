from fastapi import FastAPI, HTTPException
from db import db  # Importamos la conexión
from bson import ObjectId
from models import Libro
import requests


app = FastAPI()

# Endpoint que consume datos externos
@app.get("/data_externa/")

def obtener_datos_externos():
    try:
        # Consumimos la API pública JSONPlaceholder
        response = requests.get("https://jsonplaceholder.typicode.com/posts")
        response.raise_for_status()  # Lanza error si la respuesta no es 200
        datos = response.json()
        # Retornamos solo los primeros 5 registros como ejemplo
        return {"origen": "JSONPlaceholder", "data": datos[:5]}
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=f"Error al consumir API externa: {e}")

# Helper para convertir ObjectId a str
def libro_helper(libro) -> dict:
    return {
        "id": str(libro["_id"]),
        "titulo": libro["titulo"],
        "autor": libro["autor"],
        "anio": libro["anio"],
        "genero": libro.get("genero")
    }

# POST /libros/ → Crear libro
@app.post("/libros/")

async def crear_libro(libro: Libro):
    resultado = await db.libros.insert_one(libro.dict())
    return {"id_insertado": str(resultado.inserted_id)}

# GET /libros/ → Listar todos
@app.get("/libros/")

async def listar_libros():
    libros = []
    async for libro in db.libros.find():
        libros.append(libro_helper(libro))
    return libros

# GET /libros/{id} → Consultar por ID
@app.get("/libros/{id}")

async def obtener_libro(id: str):
    libro = await db.libros.find_one({"_id": ObjectId(id)})
    if libro:
        return libro_helper(libro)
    raise HTTPException(status_code=404, detail="Libro no encontrado")

# PUT /libros/{id} → Actualizar por ID
@app.put("/libros/{id}")

async def actualizar_libro(id: str, libro: Libro):
    resultado = await db.libros.update_one(
        {"_id": ObjectId(id)},
        {"$set": libro.dict()}
    )
    if resultado.modified_count == 1:
        return {"mensaje": "Libro actualizado"}
    raise HTTPException(status_code=404, detail="Libro no encontrado")

# DELETE /libros/{id} → Eliminar por ID
@app.delete("/libros/{id}")

async def eliminar_libro(id: str):
    resultado = await db.libros.delete_one({"_id": ObjectId(id)})
    if resultado.deleted_count == 1:
        return {"mensaje": "Libro eliminado"}
    raise HTTPException(status_code=404, detail="Libro no encontrado")